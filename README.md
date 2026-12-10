# Ubuntu Portfolio

An Ubuntu-inspired interactive portfolio for Mujahid Ali, presenting projects, experience and a résumé in a desktop-style interface.

[Visit the live portfolio](https://mujahid-ali-f.github.io/ubuntu-portfolio/)

## Features

- Browse projects, documents, experience and education in an interactive file manager.
- Search the portfolio with Ctrl/⌘ + K and view or download the résumé.
- Browse owned public repositories fetched from GitHub in the Projects directory, with search, filters, sorting, metadata, and safe README previews.
- Switch between light and dark appearance.

## Files

- `index.html` — the standalone portfolio page and current site source.
- `Ubuntu-Portfolio-Source.zip` — an older source archive; it may not reflect the current site.

## Preview locally

Open `index.html` in a modern browser or serve the repository:

```bash
python3 -m http.server 8000
```

Visit `http://localhost:8000`. Serving the files lets the app use `github-projects.json` when GitHub is unavailable; opening `index.html` directly can use the live public API, but browsers block local snapshot fetches from a `file://` page. The public repository list and homepage snapshot load when the portfolio starts. The Projects directory shares the same result and offers a manual refresh. The portfolio never requests private repositories or uses an access token. The latest result is cached in the visitor’s browser.

## Deployment

GitHub Pages publishes the root of the `main` branch. After a commit, check the Pages deployment under Actions; the live site updates when the workflow succeeds.

The **Sync public GitHub repositories** workflow refreshes the fallback snapshot daily at 03:17 UTC and can also be run manually. It writes only public repository metadata and commits only when that data changes. The workflow needs repository Actions permissions that allow `GITHUB_TOKEN` to write contents; no personal token or paid service is used. New public repositories appear from the live API immediately and are also captured in the next scheduled snapshot.

