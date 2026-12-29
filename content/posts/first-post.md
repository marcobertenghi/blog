---
date: 2026-10-25
topic: Programming
---
# From Markdown to a personal blog

The smallest useful version of this site takes one text file, wraps it in HTML, and writes it to disk. You can open the result and see every decision the generator made.

The part I like most about building it in Python is being able to follow a sentence all the way through.

1. Split the document into blocks.
2. Decide whether each block is a heading, paragraph, list, quote, or piece of code.
3. Turn the words inside each block into nodes.
4. Render those nodes into a page template.

## One tiny test

What should happen when I write `**bold**` inside a code span? I want the stars to stay there. If the parser handles emphasis first, they disappear.

It’s a small example of why the order of the steps matters. It’s also the kind of thing I want to write about here.
