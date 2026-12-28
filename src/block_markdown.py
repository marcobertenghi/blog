from block_type import BlockType, block_to_block_type
from extract_markdown import text_to_textnodes
from htmlnode import HTMLNode, ParentNode
from textnode import TextNode, TextType, text_node_to_html_node


def markdown_to_blocks(markdown: str) -> list[str]:
    new_blocks = []
    blocks = markdown.split("\n\n")

    for block in blocks:
        block = block.strip()
        if not block:
            continue
        new_blocks.append(block)

    return new_blocks


def text_to_children(text: str) -> list[HTMLNode]:
    nodes = text_to_textnodes(text)
    return [text_node_to_html_node(node) for node in nodes]


def paragraph_to_html_node(block: str) -> HTMLNode:
    text = block.replace("\n", " ")
    children = text_to_children(text)
    return ParentNode("p", children)


def heading_to_html_node(block: str) -> HTMLNode:
    prefix, text = block.split(" ", 1)
    tag = f"h{len(prefix)}"
    children = text_to_children(text)
    return ParentNode(tag, children)


def quote_to_html_node(block: str) -> HTMLNode:
    lines = block.split("\n")
    lines = [line.removeprefix(">").strip() for line in lines]
    text = " ".join(lines)
    children = text_to_children(text)
    return ParentNode("blockquote", children)


def code_to_html_node(block: str) -> HTMLNode:
    text = block[4:-3]
    text_node = TextNode(text, TextType.CODE)
    code_node = text_node_to_html_node(text_node)
    return ParentNode("pre", [code_node])


def unordered_list_to_html_node(block: str) -> HTMLNode:
    lines = block.splitlines()
    item_nodes = []
    for line in lines:
        line = line.removeprefix("- ")
        children = text_to_children(line)
        item_nodes.append(ParentNode("li", children))
    return ParentNode("ul", item_nodes)


def ordered_list_to_html_node(block: str) -> HTMLNode:
    lines = block.splitlines()
    item_nodes = []
    for line in lines:
        _, text = line.split(". ", 1)
        children = text_to_children(text)
        item_nodes.append(ParentNode("li", children))
    return ParentNode("ol", item_nodes)


def block_to_html_node(block: str) -> HTMLNode:
    block_type = block_to_block_type(block)
    match block_type:
        case BlockType.CODE:
            return code_to_html_node(block)
        case BlockType.HEADING:
            return heading_to_html_node(block)
        case BlockType.ORDERED_LIST:
            return ordered_list_to_html_node(block)
        case BlockType.UNORDERED_LIST:
            return unordered_list_to_html_node(block)
        case BlockType.QUOTE:
            return quote_to_html_node(block)
        case BlockType.PARAGRAPH:
            return paragraph_to_html_node(block)


def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)
    nodes = [block_to_html_node(block) for block in blocks]
    return ParentNode("div", nodes)
