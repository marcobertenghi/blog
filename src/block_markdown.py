from block_type import FENCE, BlockType, block_to_block_type
from extract_markdown import text_to_textnodes
from highlighting import code_node
from htmlnode import HTMLNode, ParentNode
from textnode import text_node_to_html_node


def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = []
    lines = []
    in_code = False
    for line in markdown.splitlines():
        if in_code:
            lines.append(line)
            if line == "```":
                blocks.append("\n".join(lines))
                lines = []
                in_code = False
        elif FENCE.fullmatch(line):
            if lines:
                blocks.append("\n".join(lines).strip())
            lines = [line]
            in_code = True
        elif line.strip():
            lines.append(line)
        elif lines:
            blocks.append("\n".join(lines).strip())
            lines = []
    if in_code:
        raise ValueError("Unclosed code fence")
    if lines:
        blocks.append("\n".join(lines).strip())
    return blocks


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
    opening, body = block.split("\n", 1)
    language = opening.removeprefix("```").lower()
    return ParentNode("pre", [code_node(body.removesuffix("```"), language)])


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
