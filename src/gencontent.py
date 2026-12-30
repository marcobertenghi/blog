import re
from dataclasses import dataclass
from datetime import date, datetime, timezone
from email.utils import format_datetime
from html import escape
from pathlib import Path
from urllib.parse import quote
from xml.etree import ElementTree as ET

from block_markdown import markdown_to_html_node

AUTHOR = "Marco Bertenghi"
SITE_URL = "https://marcobertenghi.github.io/blog/"
TOPICS = {
    "Neovim": "terminal",
    "Homelab": "server",
    "Pentesting": "shield",
    "Bitcoin": "bitcoin",
    "Programming": "code",
    "AI": "robot",
}
# Restrict prefixing to real tags. Code samples can contain literal href="/...".
LOCAL_URL = re.compile(r'(<(?:a|img|script|link)\b[^>]*?\s(?:href|src)=")/(?!/)')


def extract_title(markdown: str) -> str:
    for line in markdown.splitlines():
        if line.startswith("# "):
            title = line.removeprefix("# ").strip()
            if title:
                return title
    raise ValueError("No H1 title found")


@dataclass(frozen=True)
class Post:
    slug: str
    title: str
    published: date
    topic: str
    markdown: str

    @property
    def url(self) -> str:
        return f"/posts/{quote(self.slug)}/"

    @classmethod
    def read(cls, path: Path) -> "Post":
        source = path.read_text(encoding="utf-8")
        header, separator, body = source.partition("\n---\n")
        if not separator or not header.startswith("---\n"):
            raise ValueError(f"{path}: expected date and topic between --- lines")
        try:
            fields = {}
            for line in header.splitlines()[1:]:
                key, value = line.split(":", 1)
                fields[key.strip()] = value.strip()
            published = date.fromisoformat(fields["date"])
            topic = fields["topic"]
            if not topic:
                raise ValueError("empty topic")
            return cls(path.stem, extract_title(body), published, topic, body)
        except (ValueError, KeyError) as error:
            raise ValueError(f"{path}: invalid post ({error})") from error

    def time_html(self) -> str:
        return f'<time datetime="{self.published}">{self.published:%b %d, %Y}</time>'

    def topic_html(self) -> str:
        icon = TOPICS.get(self.topic, "tag")
        return (
            f'<span class="topic {icon}">'
            f'<svg aria-hidden="true"><use href="#{icon}"/></svg>'
            f"{escape(self.topic)}</span>"
        )


def post_list(posts: list[Post], *, latest: bool = False) -> str:
    if not posts:
        empty = Path("empty-posts.html").read_text(encoding="utf-8")
        return empty.replace("{{ Heading }}", "h2" if latest else "h1")
    template = Path("latest.html" if latest else "archive.html").read_text(
        encoding="utf-8"
    )
    rows = [
        f'<li><a href="{post.url}">{post.time_html()}'
        f'<span class="post-title">{escape(post.title)}</span>{post.topic_html()}'
        '<svg class="arrow" aria-hidden="true"><use href="#arrow"/></svg></a></li>'
        for post in posts
    ]
    return template.replace(
        "{{ Posts }}", '<ul class="posts">' + "\n".join(rows) + "</ul>"
    )


def write_feed(posts: list[Post], destination: Path) -> None:
    channel = ET.Element("channel")
    ET.SubElement(channel, "title").text = AUTHOR
    ET.SubElement(channel, "link").text = SITE_URL
    ET.SubElement(channel, "description").text = "Technical notes by " + AUTHOR
    for post in posts:
        item = ET.SubElement(channel, "item")
        url = SITE_URL + post.url.lstrip("/")
        ET.SubElement(item, "title").text = post.title
        ET.SubElement(item, "link").text = url
        ET.SubElement(item, "guid").text = url
        ET.SubElement(item, "category").text = post.topic
        timestamp = datetime.combine(post.published, datetime.min.time(), timezone.utc)
        ET.SubElement(item, "pubDate").text = format_datetime(timestamp, usegmt=True)
    rss = ET.Element("rss", version="2.0")
    rss.append(channel)
    ET.indent(rss)
    ET.ElementTree(rss).write(
        destination / "feed.xml", encoding="utf-8", xml_declaration=True
    )


def generate_site(content: Path, destination: Path, basepath: str) -> None:
    template = Path("template.html").read_text(encoding="utf-8")
    posts = sorted(
        (Post.read(path) for path in sorted((content / "posts").glob("*.md"))),
        key=lambda post: post.published,
        reverse=True,
    )

    def write(path: str | Path, title: str, section: str, html: str) -> None:
        page = template.replace("{{ Title }}", escape(title))
        for name in ("home", "posts", "about"):
            current = 'aria-current="page"' if name == section else ""
            page = page.replace("{{ " + name + " }}", current)
        page = page.replace("{{ Content }}", html)
        page = LOCAL_URL.sub(lambda match: match[1] + basepath, page)
        target = destination / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page, encoding="utf-8")

    def render(markdown: str) -> str:
        return markdown_to_html_node(markdown).to_html()

    intro = render((content / "index.md").read_text(encoding="utf-8"))
    home = Path("home.html").read_text(encoding="utf-8")
    home = home.replace("{{ Posts }}", post_list(posts[:5], latest=True)).replace(
        "{{ Intro }}", intro
    )
    write("index.html", AUTHOR, "home", home)

    for source in content.rglob("*.md"):
        relative = source.relative_to(content)
        if relative == Path("index.md") or relative.parts[0] == "posts":
            continue
        body = source.read_text(encoding="utf-8")
        write(
            relative.with_suffix(".html"),
            f"{extract_title(body)} · {AUTHOR}",
            relative.parts[0],
            f"<article>{render(body)}</article>",
        )

    write("posts/index.html", f"Posts · {AUTHOR}", "posts", post_list(posts))
    for post in posts:
        article = (
            '<article><a class="back" href="/posts/">← All posts</a>'
            f'<div class="meta">{post.time_html()}{post.topic_html()}</div>'
            f"{render(post.markdown)}</article>"
        )
        write(
            f"posts/{post.slug}/index.html",
            f"{post.title} · {AUTHOR}",
            "posts",
            article,
        )
    write_feed(posts, destination)
