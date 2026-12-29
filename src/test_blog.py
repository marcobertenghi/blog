import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

from block_markdown import markdown_to_html_node
from gencontent import generate_site


class TestCodeExamples(unittest.TestCase):
    def test_fence_preserves_blank_lines_and_escapes_html(self):
        source = "Before\n```html\n  <a>\n\n  &\n```\nAfter"
        self.assertEqual(
            markdown_to_html_node(source).to_html(),
            "<div><p>Before</p><pre><code>  &lt;a&gt;\n\n  &amp;\n</code></pre><p>After</p></div>",
        )

    def test_unclosed_fence(self):
        with self.assertRaisesRegex(ValueError, "Unclosed code fence"):
            markdown_to_html_node("```python\nprint(1)")

    def test_image_and_attribute_escaping(self):
        source = '![A "test" & more](/images/test.png)'
        self.assertEqual(
            markdown_to_html_node(source).to_html(),
            '<div><p><img src="/images/test.png" alt="A &quot;test&quot; &amp; more"></p></div>',
        )


class TestBlog(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.content = Path(tmp.name) / "content"
        (self.content / "posts").mkdir(parents=True)
        (self.content / "index.md").write_text("# Hello")
        (self.content / "about").mkdir()
        (self.content / "about/index.md").write_text("# About\n\n[Home](/)")
        self.output = Path(tmp.name) / "docs"

    def add_post(self, name, day, body=""):
        (self.content / f"posts/{name}.md").write_text(
            f"---\ndate: 2026-12-{day:02d}\ntopic: Tools & Tips\n---\n# {name} & notes\n\n{body}"
        )

    def test_index_archive_and_rss(self):
        for day in range(1, 7):
            self.add_post(f"post-{day}", day)
        generate_site(self.content, self.output, "/blog/")
        home = (self.output / "index.html").read_text()
        self.assertIn('src="/blog/images/terminal.webp"', home)
        self.assertLess(home.index("post-6"), home.index("post-5"))
        self.assertNotIn("post-1", home)
        archive = (self.output / "posts/index.html").read_text()
        self.assertIn('href="/blog/posts/post-1/"', archive)
        self.assertIn("Tools &amp; Tips", archive)
        items = ET.parse(self.output / "feed.xml").findall("channel/item")
        self.assertEqual(len(items), 6)
        self.assertEqual(items[0].findtext("title"), "post-6 & notes")
        self.assertEqual(
            items[0].findtext("link"),
            "https://marcobertenghi.github.io/blog/posts/post-6/",
        )

    def test_basepath_leaves_code_and_external_links_alone(self):
        self.add_post(
            "example",
            1,
            '[About](/about/) [Other](//example.com/)\n\n`<a href="/test">`',
        )
        for basepath in ["/", "/blog/"]:
            with self.subTest(basepath=basepath):
                generate_site(self.content, self.output, basepath)
                page = (self.output / "posts/example/index.html").read_text()
                self.assertIn(f'href="{basepath}about/">About</a>', page)
                self.assertIn('href="//example.com/"', page)
                self.assertIn('&lt;a href="/test"&gt;', page)
                self.assertIn(f'href="{basepath}index.css"', page)

    def test_bad_date_identifies_the_file(self):
        self.add_post("oops", 45)
        with self.assertRaisesRegex(ValueError, "oops.md"):
            generate_site(self.content, self.output, "/")

    def test_no_posts(self):
        generate_site(self.content, self.output, "/")
        for path in ("index.html", "posts/index.html"):
            html = (self.output / path).read_text()
            self.assertIn("My first post will appear here.", html)
            self.assertIn('href="/feed.xml">Follow via RSS', html)
            self.assertEqual(html.count("<h1>"), 1)
            self.assertNotIn("View all", html)
            self.assertNotIn('type="search"', html)
        self.assertTrue((self.output / "about/index.html").exists())
        self.assertEqual(ET.parse(self.output / "feed.xml").findall("channel/item"), [])

    def test_first_post_replaces_placeholder(self):
        self.add_post("debut", 1)
        generate_site(self.content, self.output, "/blog/")
        for path in ("index.html", "posts/index.html"):
            html = (self.output / path).read_text()
            self.assertNotIn("empty-posts", html)
            self.assertIn('href="/blog/posts/debut/"', html)
        self.assertIn("Latest posts", (self.output / "index.html").read_text())
        self.assertIn('type="search"', (self.output / "posts/index.html").read_text())
        self.assertEqual(
            len(ET.parse(self.output / "feed.xml").findall("channel/item")), 1
        )
