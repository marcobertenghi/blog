# Marco Bertenghi’s blog

A static blog built with Python 3.10+ and Pygments, based on a [Boot.dev project](https://www.boot.dev/courses/build-static-site-generator-python).

## Set up once

Run these commands from the project root. The build, preview and test scripts use `.venv` automatically.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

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

Use a plain-text title and one topic. `Neovim`, `Pentesting`, `Homelab`, `Programming`, `AI` and `Bitcoin` have custom icons. Any other topic gets a tag icon. The most recent five posts appear on the homepage. The archive and RSS feed include every post, including future dates. Keep drafts outside `content/` and out of the public repository.

Leave a blank line between blocks. Use backticks around identifiers with underscores. For syntax highlighting, add `python`, `go`, `c` or `html` after the opening backticks. Other languages and unlabelled blocks stay plain.

````markdown
```python
def greet(name):
    print(f"Hello, {name}!")
```
````

Put images in `static/images/` and use `![Diagram](/images/diagram.png)`. Write internal links like `[About](/about/)`. The build adds the GitHub Pages prefix.

## Preview

Run `./main.sh` from the repository root and open [the local preview](http://127.0.0.1:8888/). After an edit, run `.venv/bin/python src/main.py --preview` in another terminal and refresh. Stop the server with Ctrl+C.

## Publish on GitHub Pages

The first post automatically replaces the placeholder. The site publishes from `docs/`. Make changes in the source files and regenerate the output.

```sh
bash test.sh && ./build.sh
git status --short
```

Stage the Markdown, images and rebuilt site. Review the staged files before pushing.

```sh
git add content/posts static/images docs
git diff --cached --stat
git commit -m "Write about the quickfix window"
git push origin main
```

The production build uses `/blog/` for [GitHub Pages](https://marcobertenghi.github.io/blog/). Local previews go to the ignored `.preview/` directory.

## Customize the site

- Edit `content/index.md` for the greeting and `content/about/index.md` for the bio.
- Edit `template.html` for navigation and `home.html` for the introduction. The post lists use `latest.html`, `archive.html` or `empty-posts.html`.
- Adjust the palette and layout in `static/index.css`. The locally hosted Inter and JetBrains Mono fonts include their licenses in `static/fonts/`.
- Edit `src/gencontent.py` for topic icons, RSS and page generation. Only archive search uses JavaScript.
