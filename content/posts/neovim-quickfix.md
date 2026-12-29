---
date: 2026-12-29
topic: Neovim
---
# A project-wide search in Neovim without plugins

I wanted to find every place this generator touches `basepath`. A search with `/` only gets me through the current buffer. Opening each Python file in turn sounded tedious.

From the project root, these two commands give me a list I can work through.

```vim
:vimgrep /basepath/gj src/**/*.py
:copen
```

The `g` keeps every match on a line. The `j` keeps the cursor where it is instead of sending me straight to the first match. That second flag makes a surprising difference when I’m halfway through an edit.

## Treat the results like a reading list

Press Enter on a result to open the file at that match. Then use `:cnext` and `:cprev` to move through the list. Close the window with `:cclose` and those commands still work.

The bit I keep coming back to is `:colder`. If a second search replaces the list while I’m following a lead, I can bring the previous results back without reconstructing the search.
