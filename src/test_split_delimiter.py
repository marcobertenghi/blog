import unittest

from split_delimiter import split_nodes_delimiter
from textnode import TextNode, TextType


class TestSplitNodesDelimiter(unittest.TestCase):
    def test_split_bold(self):
        node = TextNode("This is **bold** text", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)

        self.assertEqual(
            result,
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
                TextNode(" text", TextType.TEXT),
            ],
        )

    def test_split_italic(self):
        node = TextNode("Hello _world_", TextType.TEXT)
        result = split_nodes_delimiter([node], "_", TextType.ITALIC)

        self.assertEqual(
            result,
            [
                TextNode("Hello ", TextType.TEXT),
                TextNode("world", TextType.ITALIC),
            ],
        )

    def test_split_code(self):
        node = TextNode("Use `print()` here", TextType.TEXT)
        result = split_nodes_delimiter([node], "`", TextType.CODE)

        self.assertEqual(
            result,
            [
                TextNode("Use ", TextType.TEXT),
                TextNode("print()", TextType.CODE),
                TextNode(" here", TextType.TEXT),
            ],
        )

    def test_no_delimiter(self):
        node = TextNode("Hello world", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)

        self.assertEqual(result, [node])

    def test_only_bold(self):
        node = TextNode("**Hello**", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)

        self.assertEqual(result, [TextNode("Hello", TextType.BOLD)])

    def test_multiple_bold(self):
        node = TextNode("**Hello** **world**", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)

        self.assertEqual(
            result,
            [
                TextNode("Hello", TextType.BOLD),
                TextNode(" ", TextType.TEXT),
                TextNode("world", TextType.BOLD),
            ],
        )

    def test_leading_delimiter(self):
        node = TextNode("**Hello** world", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)

        self.assertEqual(
            result,
            [
                TextNode("Hello", TextType.BOLD),
                TextNode(" world", TextType.TEXT),
            ],
        )

    def test_trailing_delimiter(self):
        node = TextNode("Hello **world**", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)

        self.assertEqual(
            result,
            [
                TextNode("Hello ", TextType.TEXT),
                TextNode("world", TextType.BOLD),
            ],
        )

    def test_unmatched_delimiter(self):
        node = TextNode("Hello **world", TextType.TEXT)

        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "**", TextType.BOLD)

    def test_unmatched_multiple_delimiters(self):
        node = TextNode("**Hello** and **world", TextType.TEXT)

        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "**", TextType.BOLD)

    def test_empty_list(self):
        result = split_nodes_delimiter([], "**", TextType.BOLD)

        self.assertEqual(result, [])

    def test_existing_bold(self):
        node = TextNode("Hello _world_", TextType.BOLD)
        result = split_nodes_delimiter([node], "_", TextType.ITALIC)

        self.assertEqual(result, [node])
        self.assertIs(result[0], node)

    def test_multiple_nodes(self):
        nodes = [
            TextNode("Hello **world**", TextType.TEXT),
            TextNode(" existing bold ", TextType.BOLD),
            TextNode("More **bold** text", TextType.TEXT),
        ]

        result = split_nodes_delimiter(nodes, "**", TextType.BOLD)

        self.assertEqual(
            result,
            [
                TextNode("Hello ", TextType.TEXT),
                TextNode("world", TextType.BOLD),
                TextNode(" existing bold ", TextType.BOLD),
                TextNode("More ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
                TextNode(" text", TextType.TEXT),
            ],
        )

    def test_successive_passes(self):
        node = TextNode(
            "Hello **world** with `code` and _italics_!",
            TextType.TEXT,
        )

        nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
        nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)

        self.assertEqual(
            nodes,
            [
                TextNode("Hello ", TextType.TEXT),
                TextNode("world", TextType.BOLD),
                TextNode(" with ", TextType.TEXT),
                TextNode("code", TextType.CODE),
                TextNode(" and ", TextType.TEXT),
                TextNode("italics", TextType.ITALIC),
                TextNode("!", TextType.TEXT),
            ],
        )


if __name__ == "__main__":
    unittest.main()
