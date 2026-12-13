# Editing Ibrahim’s portfolio on GitHub

[Website](https://ibrahimkhalil-ee.github.io/) · [Editable repository](https://github.com/ibrahimkhalil-ee/ibrahimkhalil-ee.github.io) · [Build history](https://github.com/ibrahimkhalil-ee/ibrahimkhalil-ee.github.io/actions)

## Your first edit

1. Sign in as **ibrahimkhalil-ee** and open the [repository](https://github.com/ibrahimkhalil-ee/ibrahimkhalil-ee.github.io). In **Code**, use the branch selector to start from **main**.
2. Click the **_pages** folder, then **about.md**. Click the pencil icon labeled **Edit this file**. On a narrow screen, look under the three-dot menu.
3. Find the sentence beginning “I fabricate”. Change the words inside the paragraph. Keep the surrounding HTML tags, both lines of three dashes and the text inside double braces. The Preview tab shows Markdown. The deployed site will also apply the theme.
4. Select **Commit changes** and enter a short summary such as “Update research interests”. A commit is a saved revision. Choose **Create a new branch for this commit and start a pull request** and name it `edits/about`. Click **Propose changes**, then **Create pull request**. A pull request lets you review the edits before publication.
5. Wait for **Build and deploy portfolio / build** to turn green. A skipped deploy on a pull request is expected. Under **Files changed**, check the exact wording and confirm the change contains only public information.
6. Select **Merge pull request** and confirm. Open **Actions** and select the newest run on **main**. When **build** and **deploy** are green, reload the [homepage](https://ibrahimkhalil-ee.github.io/). On a Mac press **Command+Shift+R** if you still see the old text.

For several related edits, use the branch selector to pick the same branch each time. Commit the remaining files directly to that branch and merge the pull request once. Direct commits to **main** automatically publish after a successful build.

## Where each change belongs

| What to change | File or folder | What to edit |
|---|---|---|
| Portrait | [assets/img](../assets/img/) | Upload a new vertical JPEG named `profile.jpg`. A 740 × 854 crop works well. |
| Biography, career interests and lab introduction | [_pages/about.md](../_pages/about.md) | Edit the paragraphs under `intro-copy` and “At the lab”. |
| Position, university, location, lab and second email | [_data/profile.yml](../_data/profile.yml) | Keep the field names. Update the text on the right. |
| Name and general description | [_config.yml](../_config.yml) | Edit `first_name`, `last_name` and `description`. Keep the website URL and empty base path. |
| Research overview | [_pages/research.md](../_pages/research.md) | Change the text and links under the three research headings. |
| Project grid and case studies | [_projects](../_projects/) | One file per study. The first three by `importance` appear on About. The filters live in [_pages/projects.md](../_pages/projects.md). |
| Skills and career interests | [_pages/skills.md](../_pages/skills.md) | Keep fabrication, characterization, computational work and coursework separate. |
| Papers | [_bibliography/papers.bib](../_bibliography/papers.bib) | Edit an entry or copy one and give it a new citation key. |
| Job titles, responsibilities and dates | [_data/experience.yml](../_data/experience.yml) | Edit one entry. The Experience and CV pages both read it. |
| Education, awards and service | [_pages/cv.md](../_pages/cv.md) | Update the corresponding section and upload fresh PDFs separately. |
| Teaching | [_pages/teaching.md](../_pages/teaching.md) | Edit courses, semesters and responsibilities. |
| CV and résumé downloads | [assets/pdf](../assets/pdf/) | Replace `Ibrahim_Khalil_Academic_CV.pdf` and `Ibrahim_Khalil_Resume.pdf`. |
| Main email, GitHub, Scholar, ORCID and LinkedIn | [_data/socials.yml](../_data/socials.yml) | Use identifiers such as `ibrahimete13` for LinkedIn. The template supplies the web address. |
| Contact introduction | [_pages/contact.md](../_pages/contact.md) | Update the description. The addresses come from the two profile files. |
| News and achievements | [_news](../_news/) | Copy an entry and change the filename, date and sentence. The four most recent entries appear on About. |
| Colors, fonts and spacing | [assets/css/portfolio.css](../assets/css/portfolio.css) | Change the color variables near the top in both light and dark themes. |
| Menu, page titles, link previews | [_includes](../_includes/) | `header.liquid` builds the menu. Each page supplies its title, description and order. `head.liquid` generates the search metadata. |

## Upload a new portrait or PDF

Open the destination folder, choose **Add file → Upload files**, and drop in the replacement. Match capitalization and the extension exactly. Choose the same branch as your other edits. If you change the filename, update `photo` or `resume` in `_data/profile.yml`, or `cv_pdf` in `_data/socials.yml`. Check the photo on a phone and download both documents from **CV / Resume**. The website does not regenerate the PDF text when a page changes.

## Add a project

1. Open [the micromixer example](../_projects/three-inlet-micromixer.md). Use **Copy raw file** to copy the entire document, including the opening metadata.
2. Inside **_projects**, choose **Add file → Create new file**. Use a short name like `new-study.md` and paste the copied file.
3. Give it a unique `permalink` such as `/projects/new-study/`. Set the full `title`, a compact `short` title, one-sentence `summary`, `description`, `status`, `period`, `tools`, `field` and `eyebrow`. Set `category` to Research, Course or Personal. Use a unique integer for `importance`. Smaller numbers come first.
4. Upload the approved figure in **assets/img** on the same branch. Set `img` to its path starting with `/assets/img/`. Write a useful `alt` description and a `caption` that distinguishes simulation, experiment and illustration. For a second figure, follow the `graphic` fields in [the lithography example](../_projects/computational-lithography.md).
5. Replace the body with the problem, your contribution, method, observed result or project status, and relevance. Link the paper or code only when public. Check the filters and next-project links before merging.

## Add a publication or update

For a paper, copy one complete entry in [papers.bib](../_bibliography/papers.bib). Change the identifier after the opening brace, preserve author order and check the DOI against the publisher. Separate authors with `and`. Set `selected = {true}` for a homepage highlight. Omit that field to show the paper only in Publications. Keep unpublished work on a project page until publication is confirmed.

For an update, copy [the December entry](../_news/2026-12-lithography.md) into a new dated Markdown file. Use the real date in YYYY-MM-DD format. Markdown links use square brackets for the words and parentheses for the address. A news item does not require a new page.

## If something goes wrong

- **Build fails.** Open the red run in Actions, select **build** and expand the failed step. Look for the filename or broken link. Use spaces in YAML and quote any value containing a colon followed by a space. Fix the same branch. A failed build leaves the last working deployment in place.
- **Change went live incorrectly.** Open the merged pull request, choose **Revert**, create the suggested pull request and merge it after checks pass. For a single-file change, use **History** to open the previous version, copy its raw contents, and save them as a new edit.
- **Old address changed.** Keep established project permalinks stable. Update all referring pages if moving a URL. If intentionally retiring a project or paper, also review the minimum counts in [the automated checks](../scripts/check_site.py).
- **Google visibility.** Keep [the verification file](https://ibrahimkhalil-ee.github.io/google4b553c8a2c8cdc19.html) at the repository root. The build generates [sitemap.xml](https://ibrahimkhalil-ee.github.io/sitemap.xml) and [robots.txt](https://ibrahimkhalil-ee.github.io/robots.txt). Check the existing URL-prefix property in [Search Console](https://search.google.com/search-console/). Submit `sitemap.xml` if missing and use URL Inspection for major updates. Indexing and ranking are controlled by Google.
- **Privacy.** Anyone can view files and commit history on a public branch. Keep private data, unpublished manuscripts, lab protocols, credentials and personal identifiers out of all branches, including draft branches.

The source uses al-folio with a custom [layout](../_layouts/portfolio.liquid). For routine edits, leave the workflow, Gemfile, dependency lock, Ruby version and theme configuration unchanged. The [README](../README.md) explains local testing.
