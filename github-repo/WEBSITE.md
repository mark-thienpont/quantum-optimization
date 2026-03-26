# Building a Professional Website from This Repository

This repo includes a [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) configuration for building a searchable, mobile-responsive documentation site.

## Quick Start

```bash
# 1. Install
pip install mkdocs mkdocs-material

# 2. Preview locally (auto-reloads on save)
mkdocs serve
# → http://127.0.0.1:8000

# 3. Deploy to GitHub Pages
mkdocs gh-deploy
# → https://yourusername.github.io/repo-name/
```

## What You Get

- Full-text search across all reports
- Dark / light mode toggle
- Navigation tabs and expandable sidebar
- Table of contents per page (right sidebar, follows scroll)
- Professional table styling
- Mobile-responsive layout
- Print-friendly CSS
- Permalink anchors on every heading

## Alternative Deployment

| Platform | Command / Action |
|---|---|
| **Netlify** | Drag `site/` folder to netlify.com |
| **Azure Static Web Apps** | Point to GitHub repo in Azure Portal |
| **SharePoint** | Upload `site/` contents to a document library |

## File Structure

The `mkdocs.yml` configuration maps the `reports/` markdown files to the website navigation. Edit the reports in `reports/`, and the website updates automatically on next build.
