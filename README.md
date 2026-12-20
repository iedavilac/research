# Isaí E. Dávila-Cuba — academic website

An independent, English-language Jekyll site for research, publications, and a CV.
The existing personal blog remains at https://iedavilac.github.io/.
This repository is prepared for https://iedavilac.github.io/research/.

## Start with GitHub Desktop

1. Choose **File → Add local repository** and select this `research` folder.
2. Review the files, write a commit summary, and make the initial commit on `main`.
3. Choose **Publish repository**, name it **research**, select your personal
   `iedavilac` account, and make it public for GitHub Pages on GitHub Free.
4. On GitHub, open the new repository's **Settings → Pages**. Under **Build and
   deployment**, select **Deploy from a branch**, then **main** and **/(root)**.
5. Save and wait for the Pages build. Its result appears in the repository's
   Actions tab. The site should be published at the address above.

No remote, commit, push, or publication was made during preparation. This folder
is a separate Git repository, so it must be added separately to GitHub Desktop.
Changes here will not appear in the blog's repository.

## Edit your content

The initial content was populated from the supplied CV, research statement,
and publication list on 20 December 2026. Research text is adapted for the web;
completed work, ongoing projects, and proposed directions are distinguished.
The original CV is available unchanged at `assets/files/cv.pdf`.

The publication list identifies the Schrödinger-field paper as a preprint,
whereas the supplied CV still lists it as “in preparation.” The website follows
the publication list; update the original CV separately when ready. External
links were taken from the documents and have not been independently verified.
Only the CV PDF is bundled; the research statement and publication-list PDFs
were used as sources for editable website text.

| Content | File |
| --- | --- |
| Name, role, affiliation, email, introduction, profile links | `_data/profile.yml` |
| Short research overview | `research_summary` in `_data/profile.yml` |
| Research themes and summaries | `_data/research.yml` |
| Longer research statement | `research.md` |
| Papers and preprints | `_data/publications.yml` |
| CV text, education, teaching, talks | `cv.md` |
| CV PDF | `assets/files/cv.pdf` |
| Navigation | `_data/navigation.yml` |
| Colors, spacing, typography | `assets/css/main.css` |
| Site title, description, published address | `_config.yml` |

To update the CV download, replace `assets/files/cv.pdf`. The path is already
set in `_data/profile.yml`. Optionally fill
`cv_updated`, for example `"December 2026"`. The link stays hidden while the path
is empty. Email, affiliation, role, and external profile links are also omitted
until populated. Keep the empty-string keys in the profile file.

Add research themes and papers by copying an existing entry in the corresponding
data file. Keep papers newest first. Set a publication's `selected: true` to show
it on the homepage. Up to three selected papers appear in data-file order. The full publication list is grouped
by year, newest first, and preserves your data-file order within each year.

Markdown is supported in the introduction, research summary, research themes,
and `.md` pages. For mathematics, set `math: true` in the page's front matter;
only those pages load MathJax. Use `$...$` inline or `$$...$$` for display math.

Before publishing, review the text, dates, publication status, and links. Future
affiliation or research changes should also be reflected in `_config.yml`'s description.

## Preview locally

With Ruby (including development headers), Bundler, and C/C++ build tools installed:

```sh
bundle install
bundle exec jekyll serve --baseurl /research
```

Open http://127.0.0.1:4000/research/. Stop the server with Ctrl+C. Restart it after
changing `_config.yml`. Normal content changes are rebuilt automatically.

For a production build and local link check:

```sh
JEKYLL_ENV=production bundle exec jekyll build
python3 scripts/check_site.py _site /research
```

The checker verifies local links/assets, one main heading per page, page titles,
image alternative attributes, and unresolved template syntax. External profile
and publication links should also be checked manually before publishing.

The build output, caches, and installed dependencies are ignored by Git.
Commit `Gemfile.lock` when dependencies change so local previews are reproducible.
GitHub Pages' built-in build uses its managed Jekyll environment.

## Addresses and links

`url` is the origin (`https://iedavilac.github.io`) and `baseurl` is the repository
prefix (`/research`). A page named Research is therefore at
`https://iedavilac.github.io/research/research/`.

If the repository name changes, update `baseurl` before publishing. For a custom
domain, update `url`, set `baseurl: ""`, and configure the domain in GitHub Pages.
The existing blog does not need to move.

Internal links and asset paths use Jekyll's `relative_url` filter; canonical and
social links use `absolute_url`. In data files use paths such as `/assets/files/cv.pdf`
without the repository prefix. Absolute external URLs are preserved.

## Structure

The site keeps the original project's Jekyll conventions: `_config.yml`, shared
`_layouts` and `_includes`, Markdown content, and `assets`. Navigation, profile
information, research themes, and publications now live in reusable data files.
The light/dark switch follows the visitor's system preference until they choose a
theme; that choice is saved in their browser when storage is available. The site
also includes keyboard focus styles, a skip link, and responsive layouts. Optional
MathJax is loaded only for pages that enable it.

See `NOTICE.md` and `LICENSE` for source and license information.

