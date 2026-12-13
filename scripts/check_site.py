"""Run after the production Jekyll build. Uses only the Python standard library."""
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree

site = Path('_site')
origin = 'https://ibrahimkhalil-ee.github.io'
verification = 'google4b553c8a2c8cdc19.html'
expected = ['/', '/research/', '/projects/', '/skills/', '/publications/',
            '/experience/', '/teaching/', '/cv/', '/contact/']
errors = []


def check(condition, error):
    if not condition:
        errors.append(error)


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.tags = []
        self.json = []
        self.reading = False
        self.feed(path.read_text(encoding='utf-8'))
        self.close()

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        self.tags.append((tag, attrs))
        if tag == 'script' and attrs.get('type') == 'application/ld+json':
            self.reading = True
        if tag == 'img':
            check('alt' in attrs, f'{self.path} needs an image description')

    def handle_data(self, text):
        if self.reading:
            self.json.append(text)

    def handle_endtag(self, tag):
        if tag == 'script':
            self.reading = False

    def get(self, tag, **attrs):
        return [a for t, a in self.tags if t == tag and
                all(a.get(k) == v for k, v in attrs.items())]


pages = {'/' + p.relative_to(site).as_posix().removesuffix('index.html'): Page(p)
         for p in site.rglob('index.html')}
check(all(route in pages for route in expected), 'A main page is missing')
check(len([r for r in pages if r.startswith('/projects/') and r != '/projects/'])
      >= 10, 'A project is missing')
urls = {el.text for el in ElementTree.parse(site / 'sitemap.xml').iterfind('.//{*}loc')}
check({origin + r for r in pages} <= urls, 'Missing sitemap entries')
check(origin + '/' + verification not in urls, 'Verification file in sitemap')
check(origin + '/sitemap.xml' in (site / 'robots.txt').read_text(), 'Missing sitemap in robots.txt')
check((site / verification).read_bytes() == Path(verification).read_bytes()
      and Path(verification).read_text().strip() == f'google-site-verification: {verification}',
      'Google ownership file changed')
check(not (site / 'portfolio-source.zip').exists(), 'Source archive in published site')
check((site / '404.html').exists(), 'No error page')
titles = set()
pdfs = set()
links = set()
for route, page in list(pages.items()) + [('/404.html', Page(site / '404.html'))]:
    check(len(page.get('h1')) == 1, f'{route} should have a single heading')
    check(len(page.get('title')) == 1, f'{route} needs a title')
    check(any(tag.get('href') == origin + route for tag in page.get('link', rel='canonical')),
          f'Canonical URL mismatch at {route}')
    check(any(tag.get('content') for tag in page.get('meta', name='description')),
          f'Missing description at {route}')
    check(any(tag.get('content') == origin + route for tag in page.get('meta', property='og:url')),
          f'Missing Open Graph URL at {route}')
    schema = json.loads(''.join(page.json))
    check(schema.get('url') == origin + route, f'Invalid structured URL at {route}')
    check(schema['name'] not in titles, f'Duplicate title at {route}')
    titles.add(schema['name'])
    if route == '/':
        check(schema['mainEntity']['@type'] == 'Person', 'Missing Person schema')
    if route == '/publications/':
        check(sum(a.get('href', '').startswith('https://doi.org/') for a in page.get('a')) >= 5,
              'Missing publication links')
    for tag, attrs in page.tags:
        value = attrs.get('src') or attrs.get('href')
        if not value:
            continue
        u = urlsplit(urljoin(origin + route, value))
        if u.netloc != urlsplit(origin).netloc:
            continue
        target = site / unquote(u.path).lstrip('/')
        if target.is_dir():
            target /= 'index.html'
        check(target.is_file(), f'Broken link at {route} to {value}')
        links.add(target)
        if target.suffix == '.pdf':
            pdfs.add(target)
        if u.fragment and u.path in pages:
            check(any(a.get('id') == unquote(u.fragment) for t, a in pages[u.path].tags),
                  f'Unknown fragment {value} at {route}')

check(len(pdfs) >= 2, 'Both PDF links are required')
for pdf in pdfs:
    check(pdf.read_bytes().startswith(b'%PDF-'), f'Invalid PDF {pdf}')
if errors:
    raise SystemExit('\n'.join(errors))
print(f'OK: {len(pages)} pages plus 404, {len(links)} local targets, {len(pdfs)} PDFs, '
      'publications, structured data, sitemap and Google ownership.')
