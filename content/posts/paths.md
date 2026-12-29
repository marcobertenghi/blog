---
date: 2026-11-09
topic: Programming
---
# Why my CSS worked locally but vanished on GitHub Pages

There are two different roots in this project. Locally, the home page lives at `/`. On GitHub Pages, it lives at `/blog/`.

A browser reading `href="/index.css"` starts at the root of the domain. On the published site, that skips the project directory entirely.

## Give the build one job

I keep links in the source relative to the site root and give the generator the prefix when I build. Here’s the production command.

```sh
python3 src/main.py /blog/
```

The resulting stylesheet link should look like this, even on a post several directories deep.

```html
<link rel="stylesheet" href="/blog/index.css">
```

One useful check is to open a nested post directly and follow the link back home. That catches a relative path that happens to work when you start on the homepage.
