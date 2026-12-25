import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_props_none(self):
        node = HTMLNode("p", "Hello World")
        self.assertEqual(node.props_to_html(), "")

    def test_props_empty(self):
        node = HTMLNode("p", "Hello World", props={})
        self.assertEqual(node.props_to_html(), "")

    def test_props_sinlge(self):
        node = HTMLNode("p", "Hello World", props={"class": "intro"})
        self.assertEqual(node.props_to_html(), ' class="intro"')

    def test_props_multiple(self):
        node = HTMLNode(
            "a", "Google", props={"href": "https://www.google.com", "target": "_blank"}
        )

        self.assertEqual(
            node.props_to_html(), ' href="https://www.google.com" target="_blank"'
        )


class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_b(self):
        node = LeafNode("b", "Bold text")
        self.assertEqual(node.to_html(), "<b>Bold text</b>")

    def test_leaf_to_html_no_tag(self):
        node = LeafNode(None, "Raw text")
        self.assertEqual(node.to_html(), "Raw text")

    def test_leaf_to_html_link(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(
            node.to_html(),
            '<a href="https://www.google.com">Click me!</a>',
        )

    def test_leaf_to_html_multiple_props(self):
        node = LeafNode(
            "a",
            "Google",
            {"href": "https://www.google.com", "target": "_blank"},
        )
        self.assertEqual(
            node.to_html(),
            '<a href="https://www.google.com" target="_blank">Google</a>',
        )

    def test_leaf_to_html_empty_value(self):
        node = LeafNode("p", "")
        self.assertEqual(node.to_html(), "<p></p>")

    def test_leaf_to_html_no_value(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()


class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_multiple_children(self):
        node = ParentNode(
            "p",
            [
                LeafNode("b", "Bold"),
                LeafNode("i", "Italic"),
                LeafNode("u", "Underline"),
            ],
        )
        self.assertEqual(
            node.to_html(),
            "<p><b>Bold</b><i>Italic</i><u>Underline</u></p>",
        )

    def test_to_html_mixed_children(self):
        node = ParentNode(
            "p",
            [
                LeafNode(None, "This is "),
                LeafNode("b", "bold"),
                LeafNode(None, " and "),
                LeafNode("i", "italic"),
                LeafNode(None, "."),
            ],
        )
        self.assertEqual(
            node.to_html(),
            "<p>This is <b>bold</b> and <i>italic</i>.</p>",
        )

    def test_to_html_with_props(self):
        node = ParentNode(
            "div",
            [LeafNode("p", "Hello")],
            {"class": "container", "id": "main"},
        )
        self.assertEqual(
            node.to_html(),
            '<div class="container" id="main"><p>Hello</p></div>',
        )

    def test_to_html_nested_props(self):
        node = ParentNode(
            "div",
            [
                ParentNode(
                    "p",
                    [
                        LeafNode(None, "Visit "),
                        LeafNode("a", "Google", {"href": "https://google.com"}),
                    ],
                    {"class": "intro"},
                ),
            ],
            {"id": "main"},
        )
        self.assertEqual(
            node.to_html(),
            '<div id="main"><p class="intro">'
            'Visit <a href="https://google.com">Google</a>'
            "</p></div>",
        )

    def test_to_html_multiple_parents(self):
        node = ParentNode(
            "div",
            [
                ParentNode("p", [LeafNode("b", "First")]),
                ParentNode("p", [LeafNode("i", "Second")]),
            ],
        )
        self.assertEqual(
            node.to_html(),
            "<div><p><b>First</b></p><p><i>Second</i></p></div>",
        )

    def test_to_html_no_tag(self):
        node = ParentNode(None, [LeafNode("p", "Hello")])
        with self.assertRaises(ValueError):
            node.to_html()

    def test_to_html_no_children(self):
        node = ParentNode("div", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_to_html_empty_children(self):
        node = ParentNode("div", [])
        self.assertEqual(node.to_html(), "<div></div>")

    def test_to_html_invalid_child(self):
        node = ParentNode("div", [LeafNode("p", None)])
        with self.assertRaises(ValueError):
            node.to_html()


if __name__ == "__main__":
    unittest.main()
