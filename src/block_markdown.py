def markdown_to_blocks(markdown: str) -> list[str]:
    new_blocks = []
    blocks = markdown.split("\n\n")

    for block in blocks:
        block = block.strip()
        if not block:
            continue
        new_blocks.append(block)

    return new_blocks
