import unittest

from extract_markdown import (
    extract_markdown_images,
    extract_markdown_links,
    split_nodes_image,
    split_nodes_link,
    text_to_textnodes,
)
from split_delimiter import split_nodes_delimiter
from textnode import TextNode, TextType


class TestExtractMarkdownImages(unittest.TestCase):
    def test_single_image(self):
        text = "This is an ![image](https://example.com/image.png)"
        result = extract_markdown_images(text)

        self.assertEqual(result, [("image", "https://example.com/image.png")])

    def test_multiple_images(self):
        text = "![first](first.png) and ![second](second.jpg)"
        result = extract_markdown_images(text)

        self.assertEqual(
            result,
            [
                ("first", "first.png"),
                ("second", "second.jpg"),
            ],
        )

    def test_image_with_spaces_in_alt(self):
        text = "![A beautiful mountain landscape](mountain.png)"
        result = extract_markdown_images(text)

        self.assertEqual(result, [("A beautiful mountain landscape", "mountain.png")])

    def test_image_empty_alt(self):
        text = "![](image.png)"
        result = extract_markdown_images(text)

        self.assertEqual(result, [("", "image.png")])

    def test_image_relative_path(self):
        text = "![Logo](./images/logo.png)"
        result = extract_markdown_images(text)

        self.assertEqual(result, [("Logo", "./images/logo.png")])

    def test_image_with_query_parameters(self):
        text = "![Photo](https://example.com/image.png?width=500&height=300)"
        result = extract_markdown_images(text)

        self.assertEqual(
            result,
            [("Photo", "https://example.com/image.png?width=500&height=300")],
        )

    def test_no_images(self):
        text = "This is just plain text."
        self.assertEqual(extract_markdown_images(text), [])

    def test_ignore_links(self):
        text = "[Google](https://google.com)"
        self.assertEqual(extract_markdown_images(text), [])

    def test_mixed_images_and_links(self):
        text = "![Logo](logo.png) and [Google](https://google.com)"
        result = extract_markdown_images(text)

        self.assertEqual(result, [("Logo", "logo.png")])

    def test_malformed_image(self):
        text = "![Broken](image.png"
        self.assertEqual(extract_markdown_images(text), [])

    def test_empty_string(self):
        self.assertEqual(extract_markdown_images(""), [])


class TestExtractMarkdownLinks(unittest.TestCase):
    def test_single_link(self):
        text = "Visit [Google](https://google.com)"
        result = extract_markdown_links(text)

        self.assertEqual(result, [("Google", "https://google.com")])

    def test_multiple_links(self):
        text = "[Google](https://google.com) and [GitHub](https://github.com)"
        result = extract_markdown_links(text)

        self.assertEqual(
            result,
            [
                ("Google", "https://google.com"),
                ("GitHub", "https://github.com"),
            ],
        )

    def test_link_with_spaces(self):
        text = "[Click here to visit Google](https://google.com)"
        result = extract_markdown_links(text)

        self.assertEqual(result, [("Click here to visit Google", "https://google.com")])

    def test_link_relative_path(self):
        text = "[About](./about.html)"
        result = extract_markdown_links(text)

        self.assertEqual(result, [("About", "./about.html")])

    def test_link_with_query_parameters(self):
        text = "[Search](https://google.com/search?q=python&lang=en)"
        result = extract_markdown_links(text)

        self.assertEqual(
            result,
            [("Search", "https://google.com/search?q=python&lang=en")],
        )

    def test_link_with_fragment(self):
        text = "[Introduction](https://example.com/docs#introduction)"
        result = extract_markdown_links(text)

        self.assertEqual(
            result,
            [("Introduction", "https://example.com/docs#introduction")],
        )

    def test_no_links(self):
        text = "This is just plain text."
        self.assertEqual(extract_markdown_links(text), [])

    def test_ignore_images(self):
        text = "![Logo](https://example.com/logo.png)"
        self.assertEqual(extract_markdown_links(text), [])

    def test_mixed_images_and_links(self):
        text = "![Logo](logo.png) and [Google](https://google.com)"
        result = extract_markdown_links(text)

        self.assertEqual(result, [("Google", "https://google.com")])

    def test_malformed_link(self):
        text = "[Broken](https://example.com"
        self.assertEqual(extract_markdown_links(text), [])

    def test_empty_string(self):
        self.assertEqual(extract_markdown_links(""), [])


class TestSplitNodesLink(unittest.TestCase):
    def test_single_link(self):
        node = TextNode("Visit [Google](https://google.com) today.", TextType.TEXT)
        result = split_nodes_link([node])

        self.assertEqual(
            result,
            [
                TextNode("Visit ", TextType.TEXT),
                TextNode("Google", TextType.LINK, "https://google.com"),
                TextNode(" today.", TextType.TEXT),
            ],
        )

    def test_multiple_links(self):
        node = TextNode(
            "Visit [Google](https://google.com) and [GitHub](https://github.com)",
            TextType.TEXT,
        )
        result = split_nodes_link([node])

        self.assertEqual(
            result,
            [
                TextNode("Visit ", TextType.TEXT),
                TextNode("Google", TextType.LINK, "https://google.com"),
                TextNode(" and ", TextType.TEXT),
                TextNode("GitHub", TextType.LINK, "https://github.com"),
            ],
        )

    def test_only_link(self):
        node = TextNode("[Google](https://google.com)", TextType.TEXT)
        result = split_nodes_link([node])

        self.assertEqual(
            result,
            [TextNode("Google", TextType.LINK, "https://google.com")],
        )

    def test_leading_link(self):
        node = TextNode("[Google](url) is useful", TextType.TEXT)
        result = split_nodes_link([node])

        self.assertEqual(
            result,
            [
                TextNode("Google", TextType.LINK, "url"),
                TextNode(" is useful", TextType.TEXT),
            ],
        )

    def test_consecutive_links(self):
        node = TextNode("[Google](url1)[GitHub](url2)", TextType.TEXT)
        result = split_nodes_link([node])

        self.assertEqual(
            result,
            [
                TextNode("Google", TextType.LINK, "url1"),
                TextNode("GitHub", TextType.LINK, "url2"),
            ],
        )

    def test_duplicate_links(self):
        node = TextNode("[Google](url) and [Google](url)", TextType.TEXT)
        result = split_nodes_link([node])

        self.assertEqual(
            result,
            [
                TextNode("Google", TextType.LINK, "url"),
                TextNode(" and ", TextType.TEXT),
                TextNode("Google", TextType.LINK, "url"),
            ],
        )

    def test_no_links(self):
        node = TextNode("Just some plain text.", TextType.TEXT)
        result = split_nodes_link([node])

        self.assertEqual(result, [node])

    def test_ignore_images(self):
        node = TextNode("![Logo](logo.png)", TextType.TEXT)
        result = split_nodes_link([node])

        self.assertEqual(result, [node])

    def test_ignore_non_text_node(self):
        node = TextNode("[Google](url)", TextType.BOLD)
        result = split_nodes_link([node])

        self.assertEqual(result, [node])
        self.assertIs(result[0], node)

    def test_multiple_nodes(self):
        nodes = [
            TextNode("Visit [Google](url1)", TextType.TEXT),
            TextNode(" and ", TextType.BOLD),
            TextNode("[GitHub](url2)", TextType.TEXT),
        ]
        result = split_nodes_link(nodes)

        self.assertEqual(
            result,
            [
                TextNode("Visit ", TextType.TEXT),
                TextNode("Google", TextType.LINK, "url1"),
                TextNode(" and ", TextType.BOLD),
                TextNode("GitHub", TextType.LINK, "url2"),
            ],
        )

    def test_malformed_link(self):
        node = TextNode("Visit [Google](url", TextType.TEXT)
        result = split_nodes_link([node])

        self.assertEqual(result, [node])

    def test_empty_list(self):
        self.assertEqual(split_nodes_link([]), [])


class TestInlineMarkdownIntegration(unittest.TestCase):
    def test_images_and_links(self):
        node = TextNode(
            "See ![Logo](logo.png) and visit [Google](https://google.com).",
            TextType.TEXT,
        )

        nodes = split_nodes_image([node])
        nodes = split_nodes_link(nodes)

        self.assertEqual(
            nodes,
            [
                TextNode("See ", TextType.TEXT),
                TextNode("Logo", TextType.IMAGE, "logo.png"),
                TextNode(" and visit ", TextType.TEXT),
                TextNode("Google", TextType.LINK, "https://google.com"),
                TextNode(".", TextType.TEXT),
            ],
        )

    def test_identical_image_and_link(self):
        node = TextNode("![Google](url) and [Google](url)", TextType.TEXT)

        nodes = split_nodes_image([node])
        nodes = split_nodes_link(nodes)

        self.assertEqual(
            nodes,
            [
                TextNode("Google", TextType.IMAGE, "url"),
                TextNode(" and ", TextType.TEXT),
                TextNode("Google", TextType.LINK, "url"),
            ],
        )

    def test_all_inline_types(self):
        node = TextNode(
            "This is **bold**, _italic_, `code`, ![image](img.png) and [link](url).",
            TextType.TEXT,
        )

        nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
        nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
        nodes = split_nodes_image(nodes)
        nodes = split_nodes_link(nodes)

        self.assertEqual(
            nodes,
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
                TextNode(", ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(", ", TextType.TEXT),
                TextNode("code", TextType.CODE),
                TextNode(", ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "img.png"),
                TextNode(" and ", TextType.TEXT),
                TextNode("link", TextType.LINK, "url"),
                TextNode(".", TextType.TEXT),
            ],
        )


class TestTextToTextNodes(unittest.TestCase):
    def test_plain_text(self):
        result = text_to_textnodes("Hello world")

        self.assertEqual(result, [TextNode("Hello world", TextType.TEXT)])

    def test_bold(self):
        result = text_to_textnodes("Hello **world**")

        self.assertEqual(
            result,
            [
                TextNode("Hello ", TextType.TEXT),
                TextNode("world", TextType.BOLD),
            ],
        )

    def test_italic(self):
        result = text_to_textnodes("Hello _world_")

        self.assertEqual(
            result,
            [
                TextNode("Hello ", TextType.TEXT),
                TextNode("world", TextType.ITALIC),
            ],
        )

    def test_code(self):
        result = text_to_textnodes("Use `print()` here")

        self.assertEqual(
            result,
            [
                TextNode("Use ", TextType.TEXT),
                TextNode("print()", TextType.CODE),
                TextNode(" here", TextType.TEXT),
            ],
        )

    def test_image(self):
        result = text_to_textnodes("See ![Logo](logo.png) here")

        self.assertEqual(
            result,
            [
                TextNode("See ", TextType.TEXT),
                TextNode("Logo", TextType.IMAGE, "logo.png"),
                TextNode(" here", TextType.TEXT),
            ],
        )

    def test_link(self):
        result = text_to_textnodes("Visit [Google](https://google.com)")

        self.assertEqual(
            result,
            [
                TextNode("Visit ", TextType.TEXT),
                TextNode("Google", TextType.LINK, "https://google.com"),
            ],
        )

    def test_all_text_types(self):
        text = (
            "This is **text** with an _italic_ word and a `code block` "
            "and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) "
            "and a [link](https://boot.dev)"
        )

        result = text_to_textnodes(text)

        self.assertEqual(
            result,
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode(
                    "obi wan image",
                    TextType.IMAGE,
                    "https://i.imgur.com/fJRm4Vk.jpeg",
                ),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ],
        )

    def test_multiple_bold(self):
        result = text_to_textnodes("**Hello** and **world**")

        self.assertEqual(
            result,
            [
                TextNode("Hello", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("world", TextType.BOLD),
            ],
        )

    def test_adjacent_formatting(self):
        result = text_to_textnodes("**bold**_italic_`code`")

        self.assertEqual(
            result,
            [
                TextNode("bold", TextType.BOLD),
                TextNode("italic", TextType.ITALIC),
                TextNode("code", TextType.CODE),
            ],
        )

    def test_code_preserves_markdown(self):
        result = text_to_textnodes("`**bold** and _italic_`")

        self.assertEqual(
            result,
            [TextNode("**bold** and _italic_", TextType.CODE)],
        )

    def test_code_preserves_links(self):
        result = text_to_textnodes("`[Google](https://google.com)`")

        self.assertEqual(
            result,
            [TextNode("[Google](https://google.com)", TextType.CODE)],
        )

    def test_url_with_underscores(self):
        result = text_to_textnodes("[GitHub](https://github.com/my_repo)")

        self.assertEqual(
            result,
            [TextNode("GitHub", TextType.LINK, "https://github.com/my_repo")],
        )

    def test_image_with_underscores(self):
        result = text_to_textnodes("![My image](images/my_image.png)")

        self.assertEqual(
            result,
            [TextNode("My image", TextType.IMAGE, "images/my_image.png")],
        )

    def test_whitespace_preservation(self):
        result = text_to_textnodes("  **Hello**   _world_  ")

        self.assertEqual(
            result,
            [
                TextNode("  ", TextType.TEXT),
                TextNode("Hello", TextType.BOLD),
                TextNode("   ", TextType.TEXT),
                TextNode("world", TextType.ITALIC),
                TextNode("  ", TextType.TEXT),
            ],
        )

    def test_empty_string(self):
        self.assertEqual(text_to_textnodes(""), [])

    def test_unmatched_bold(self):
        with self.assertRaises(ValueError):
            text_to_textnodes("This is **invalid")

    def test_unmatched_italic(self):
        with self.assertRaises(ValueError):
            text_to_textnodes("This is _invalid")

    def test_unmatched_code(self):
        with self.assertRaises(ValueError):
            text_to_textnodes("This is `invalid")


if __name__ == "__main__":
    unittest.main()
