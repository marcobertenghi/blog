import unittest

from block_markdown import markdown_to_blocks
from block_type import BlockType, block_to_block_type


class TestMarkdownToBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)

        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\n"
                "This is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_single_block(self):
        md = "Hello world"
        self.assertEqual(markdown_to_blocks(md), ["Hello world"])

    def test_two_blocks(self):
        md = "Hello\n\nWorld"
        self.assertEqual(markdown_to_blocks(md), ["Hello", "World"])

    def test_single_newline(self):
        md = "Hello\nWorld"
        self.assertEqual(markdown_to_blocks(md), ["Hello\nWorld"])

    def test_excessive_newlines(self):
        md = "Hello\n\n\n\nWorld\n\n\n\nAgain"
        self.assertEqual(markdown_to_blocks(md), ["Hello", "World", "Again"])

    def test_odd_number_of_newlines(self):
        md = "Hello\n\n\n\n\nWorld"
        self.assertEqual(markdown_to_blocks(md), ["Hello", "World"])

    def test_leading_and_trailing_whitespace(self):
        md = "  Hello  \n\n  World  "
        self.assertEqual(markdown_to_blocks(md), ["Hello", "World"])

    def test_leading_and_trailing_newlines(self):
        md = "\n\n\nHello\n\nWorld\n\n\n"
        self.assertEqual(markdown_to_blocks(md), ["Hello", "World"])

    def test_whitespace_only_block(self):
        md = "Hello\n\n   \n\nWorld"
        self.assertEqual(markdown_to_blocks(md), ["Hello", "World"])

    def test_empty_string(self):
        self.assertEqual(markdown_to_blocks(""), [])

    def test_only_whitespace(self):
        self.assertEqual(markdown_to_blocks("   "), [])

    def test_only_newlines(self):
        self.assertEqual(markdown_to_blocks("\n\n\n\n\n"), [])

    def test_only_tabs(self):
        self.assertEqual(markdown_to_blocks("\t\t\t"), [])

    def test_preserve_internal_whitespace(self):
        md = "Hello    world\n\nThis  is   a test"
        self.assertEqual(
            markdown_to_blocks(md),
            ["Hello    world", "This  is   a test"],
        )

    def test_preserve_inline_markdown(self):
        md = "**Bold** and _italic_\n\n`code` and [Google](https://google.com)"
        self.assertEqual(
            markdown_to_blocks(md),
            [
                "**Bold** and _italic_",
                "`code` and [Google](https://google.com)",
            ],
        )

    def test_heading_and_paragraph(self):
        md = """
# Main Heading

This is a paragraph.

## Subheading

Another paragraph.
"""
        self.assertEqual(
            markdown_to_blocks(md),
            [
                "# Main Heading",
                "This is a paragraph.",
                "## Subheading",
                "Another paragraph.",
            ],
        )

    def test_unordered_list(self):
        md = """
- First item
- Second item
- Third item

Another paragraph.
"""
        self.assertEqual(
            markdown_to_blocks(md),
            [
                "- First item\n- Second item\n- Third item",
                "Another paragraph.",
            ],
        )

    def test_ordered_list(self):
        md = """
1. First item
2. Second item
3. Third item

Another paragraph.
"""
        self.assertEqual(
            markdown_to_blocks(md),
            [
                "1. First item\n2. Second item\n3. Third item",
                "Another paragraph.",
            ],
        )

    def test_blockquote(self):
        md = """
> This is a quote
> spanning multiple lines

This is a paragraph.
"""
        self.assertEqual(
            markdown_to_blocks(md),
            [
                "> This is a quote\n> spanning multiple lines",
                "This is a paragraph.",
            ],
        )


class TestBlockToBlockType(unittest.TestCase):
    # Paragraphs

    def test_paragraph(self):
        block = "This is a regular paragraph."
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_multiline_paragraph(self):
        block = "This is a paragraph.\nThis is another line."
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_paragraph_with_inline_markdown(self):
        block = "This is **bold**, _italic_ and `code`."
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_empty_block(self):
        self.assertEqual(block_to_block_type(""), BlockType.PARAGRAPH)

    # Headings

    def test_heading(self):
        block = "# Hello world"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)

    def test_all_heading_levels(self):
        for i in range(1, 7):
            with self.subTest(level=i):
                block = f"{'#' * i} Heading"
                self.assertEqual(block_to_block_type(block), BlockType.HEADING)

    def test_heading_too_many_hashes(self):
        block = "####### Invalid heading"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_heading_without_space(self):
        block = "##Invalid heading"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_heading_only_hash(self):
        block = "#"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_hash_in_paragraph(self):
        block = "This is # not a heading"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    # Code blocks

    def test_code_block(self):
        block = "```\nprint('Hello world')\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)

    def test_multiline_code_block(self):
        block = "```\nx = 10\ny = 20\nprint(x + y)\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)

    def test_empty_code_block(self):
        block = "```\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)

    def test_code_missing_closing_backticks(self):
        block = "```\nprint('Hello')"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_code_missing_opening_backticks(self):
        block = "print('Hello')\n```"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_code_single_fence(self):
        block = "```"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_inline_triple_backticks(self):
        block = "```Hello world```"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_code_containing_markdown(self):
        block = "```\n# Heading\n> Quote\n- List item\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)

    # Quotes

    def test_quote(self):
        block = "> This is a quote"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

    def test_multiline_quote(self):
        block = "> First line\n> Second line\n> Third line"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

    def test_quote_without_spaces(self):
        block = ">First line\n>Second line"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

    def test_quote_mixed_spacing(self):
        block = "> First line\n>Second line\n> Third line"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

    def test_invalid_quote(self):
        block = "> First line\nSecond line\n> Third line"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_quote_only_last_line(self):
        block = "First line\n> Second line"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    # Unordered lists

    def test_unordered_list(self):
        block = "- Apple\n- Banana\n- Orange"
        self.assertEqual(block_to_block_type(block), BlockType.UNORDERED_LIST)

    def test_single_unordered_item(self):
        block = "- Apple"
        self.assertEqual(block_to_block_type(block), BlockType.UNORDERED_LIST)

    def test_unordered_list_without_space(self):
        block = "-Apple\n-Banana"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_invalid_unordered_list(self):
        block = "- Apple\nBanana\n- Orange"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_unordered_list_wrong_marker(self):
        block = "* Apple\n* Banana"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    # Ordered lists

    def test_ordered_list(self):
        block = "1. Apple\n2. Banana\n3. Orange"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)

    def test_single_ordered_item(self):
        block = "1. Apple"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)

    def test_ordered_list_starting_at_zero(self):
        block = "0. Apple\n1. Banana"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_ordered_list_starting_at_two(self):
        block = "2. Apple\n3. Banana"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_ordered_list_skipped_number(self):
        block = "1. Apple\n3. Banana"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_ordered_list_duplicate_number(self):
        block = "1. Apple\n1. Banana"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_ordered_list_without_space(self):
        block = "1.Apple\n2.Banana"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_ordered_list_missing_period(self):
        block = "1 Apple\n2 Banana"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_ordered_list_double_digits(self):
        block = "\n".join(f"{i}. Item {i}" for i in range(1, 13))
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)

    def test_ordered_list_invalid_line(self):
        block = "1. Apple\n2. Banana\nOrange"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_mixed_list_types(self):
        block = "1. Apple\n- Banana\n3. Orange"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)


if __name__ == "__main__":
    unittest.main()
