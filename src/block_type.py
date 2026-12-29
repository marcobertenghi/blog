import re
from enum import Enum

FENCE = re.compile(r"```[\w.+#-]*")


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def block_to_block_type(block: str) -> BlockType:
    if re.match(r"^#{1,6} ", block):
        return BlockType.HEADING

    lines = block.splitlines()

    if len(lines) >= 2 and FENCE.fullmatch(lines[0]) and lines[-1] == "```":
        return BlockType.CODE

    if lines and all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    if lines and all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST

    if lines and all(
        line.startswith(f"{i}. ") for i, line in enumerate(lines, start=1)
    ):
        return BlockType.ORDERED_LIST

    # Fallback
    return BlockType.PARAGRAPH
