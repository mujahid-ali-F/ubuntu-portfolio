# Ubuntu Portfolio

An Ubuntu-inspired interactive portfolio for Mujahid Ali, presenting projects, experience and a résumé in a desktop-style interface.

[Visit the live portfolio](https://mujahid-ali-f.github.io/ubuntu-portfolio/)

## Features

- Browse projects, documents, experience and education in an interactive file manager.
- Search the portfolio with Ctrl/⌘ + K and view or download the résumé.
- Browse public repositories fetched from GitHub in the Projects directory.
- Switch between light and dark appearance.

## Files

- `index.html` — the standalone portfolio page and current site source.
- `Ubuntu-Portfolio-Source.zip` — an older source archive; it may not reflect the current site.

## Preview locally

Open `index.html` in a modern browser or serve the repository:

```bash
python3 -m http.server 8000
```

Visit `http://localhost:8000`. The GitHub project list requires network access and is subject to GitHub API rate limits.

## Deployment

GitHub Pages publishes the root of the `main` branch. After a commit, check the Pages deployment under Actions; the live site updates when the workflow succeeds.
