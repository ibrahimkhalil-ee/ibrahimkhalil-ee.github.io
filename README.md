# Md. Ibrahim Khalil

[Visit the portfolio](https://ibrahimkhalil-ee.github.io/) · [Projects](https://ibrahimkhalil-ee.github.io/projects/) · [Publications](https://ibrahimkhalil-ee.github.io/publications/) · [CV and résumé](https://ibrahimkhalil-ee.github.io/cv/)

Electrical Engineering Ph.D. research at Iowa State University. This site covers thin-film fabrication, microfluidics, computational lithography and sparse wafer metrology.

## Editing this site

**Start with the [file map and maintenance guide](docs/MAINTENANCE.md).** For a quick biography update, open [About](_pages/about.md) and use GitHub’s pencil button. For project changes, edit the corresponding [project file](_projects/).

The editable source lives in this repository. GitHub Actions builds the files directly with Ruby 3.3.14, Node 22 and the dependency versions in [Gemfile.lock](Gemfile.lock). [Build and deploy portfolio](.github/workflows/deploy.yml) tests pull requests into `main` and pushes to `redesign/**`. Only a successful build of `main` can deploy to Pages. The checks cover site navigation, local links and files, both PDF downloads, publications, structured data, the sitemap and Google verification.

## Local preview

With Ruby, Bundler, Python 3.9+ and Node installed, run the following in the repository folder.

```sh
bundle install
bundle exec jekyll serve
```

Open [the local site](http://127.0.0.1:4000/). Stop the server with Control+C. To reproduce the production checks, run

```sh
JEKYLL_ENV=production bundle exec jekyll build --trace
python3 scripts/check_site.py
```

## Credits

The site extends [al-folio](https://github.com/alshedivat/al-folio) through `al_folio_core` 1.0.15. The original [license](LICENSE) and font licenses are included. The portrait appears on the [Iowa State lab page](https://lque.ece.iastate.edu/people.html).

The [lithography example](_projects/computational-lithography.md) includes a benchmark input and reference from [LithoSim](https://dw-hongquan.github.io/LithoSim/) by He et al. with a model prediction and difference map, under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). The [etch-depth plots](_projects/bosch-sparse-metrology.md) use the [public analysis](https://github.com/ibrahimkhalil-ee/bosch-sparse-metrology) of [Sayyed et al.](https://doi.org/10.5281/zenodo.17122442) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Device schematics are identified in captions. Asset-specific rights and licenses apply separately from the theme license.
