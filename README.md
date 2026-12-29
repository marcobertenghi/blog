# Marco Bertenghi’s blog

A static blog built with Python 3.10 or newer and the standard library. The generator started as a [Boot.dev project](https://www.boot.dev/courses/build-static-site-generator-python).

## Write a post

Create a Markdown file directly in `content/posts/`. For example, `content/posts/quickfix.md` becomes `/blog/posts/quickfix/` after publishing. Keep the filename stable when editing the title.

```markdown
---
date: 2026-12-29
topic: Neovim
---
# A shortcut worth keeping

What took me three steps yesterday takes one today.

## The command

Use `:copen` to open the quickfix window.
```

Use a plain-text title and one topic. Neovim, Pentesting, Homelab, Programming and Bitcoin have custom icons. Any other topic gets a tag icon. The most recent five posts appear on the homepage. The archive and RSS feed include every post, including future dates. Keep drafts outside `content/` and out of the public repository.

Leave a blank line between blocks. The parser supports headings, paragraphs, quotes, lists, bold, italics, links, images, inline code and triple-backtick code blocks. Use backticks around identifiers with underscores. Language names on fences are optional. Code is displayed as plain text.

Put images in `static/images/` and use `![Diagram](/images/diagram.png)`. Write internal links like `[About](/about/)`. The build adds the GitHub Pages prefix.

## Preview

Run `./main.sh` from the repository root and open [the local preview](http://127.0.0.1:8888/). After an edit, run `python3 src/main.py --preview` in another terminal and refresh. Stop the server with Ctrl+C.

## Publish on GitHub Pages

Before the first push, review the About page and replace or remove the six sample posts. The site publishes from `docs/`. Make changes in the source files and regenerate the output.

```sh
bash test.sh && ./build.sh
git status --short
```

For the initial redesign, stage the complete set of source and output changes with `git add .gitignore README.md '*.html' main.sh src content static docs`. For a routine post, the shorter command below covers the Markdown, images and rebuilt site. Review the staged files before pushing.

```sh
git add content/posts static/images docs
git diff --cached --stat
git commit -m "Write about the quickfix window"
git push origin main
```

The production build uses `/blog/` for [GitHub Pages](https://marcobertenghi.github.io/blog/). Local previews go to the ignored `.preview/` directory.

## Customize the site

- Edit `content/index.md` for the greeting and `content/about/index.md` for the bio.
- Edit `template.html` for shared navigation, `home.html` for the homepage and `archive.html` for the post archive.
- Adjust the palette and layout in `static/index.css`. The locally hosted Inter and JetBrains Mono fonts include their licenses in `static/fonts/`.
- Edit `src/gencontent.py` for topic icons, RSS and page generation. Only archive search uses JavaScript.
