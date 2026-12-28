import unittest

from gencontent import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_simple_title(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_multiple_words(self):
        self.assertEqual(extract_title("# Hello World"), "Hello World")

    def test_extra_whitespace(self):
        self.assertEqual(extract_title("#   Hello World   "), "Hello World")

    def test_title_after_paragraph(self):
        md = "Some introductory text.\n\n# My Title"
        self.assertEqual(extract_title(md), "My Title")

    def test_title_after_subheading(self):
        md = "## Subtitle\n\n# Main Title"
        self.assertEqual(extract_title(md), "Main Title")

    def test_multiple_titles(self):
        md = "# First Title\n\n# Second Title"
        self.assertEqual(extract_title(md), "First Title")

    def test_title_with_hash(self):
        self.assertEqual(extract_title("# C# Programming"), "C# Programming")

    def test_title_with_special_characters(self):
        md = "# Hello, World! (2026)"
        self.assertEqual(extract_title(md), "Hello, World! (2026)")

    def test_title_with_unicode(self):
        self.assertEqual(extract_title("# Zürich und Rümlang"), "Zürich und Rümlang")

    def test_title_with_inline_markdown(self):
        md = "# Hello **world**"
        self.assertEqual(extract_title(md), "Hello **world**")

    def test_empty_heading_before_valid_title(self):
        md = "#   \n\n# Valid Title"
        self.assertEqual(extract_title(md), "Valid Title")

    def test_full_document(self):
        md = """
# My Website

Welcome to my **website**.

## Introduction

This is a paragraph.

- First item
- Second item
"""
        self.assertEqual(extract_title(md), "My Website")

    def test_no_heading(self):
        with self.assertRaises(ValueError):
            extract_title("Just a regular paragraph.")

    def test_invalid_heading_levels(self):
        for level in range(2, 7):
            with self.subTest(level=level):
                md = f"{'#' * level} Invalid Title"
                with self.assertRaises(ValueError):
                    extract_title(md)

    def test_missing_space(self):
        with self.assertRaises(ValueError):
            extract_title("#Invalid")

    def test_hash_inside_paragraph(self):
        with self.assertRaises(ValueError):
            extract_title("This is # not a heading")

    def test_only_hash(self):
        with self.assertRaises(ValueError):
            extract_title("#")

    def test_empty_title(self):
        with self.assertRaises(ValueError):
            extract_title("#   ")

    def test_empty_string(self):
        with self.assertRaises(ValueError):
            extract_title("")

    def test_whitespace_only(self):
        with self.assertRaises(ValueError):
            extract_title("   \n\n   ")


if __name__ == "__main__":
    unittest.main()
