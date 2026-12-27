from textnode import TextNode, TextType


def split_nodes_delimiter(
    old_nodes: list["TextNode"], delimiter: str, text_type: TextType
) -> list["TextNode"]:
    new_nodes = []

    for node in old_nodes:
        if node.text_type is not TextType.TEXT:
            new_nodes.append(node)
            continue

        sections = node.text.split(delimiter)

        if len(sections) % 2 == 0:
            raise ValueError(f"Unmatched delimiter in {delimiter!r} in {node.text!r}")

        for i, section in enumerate(sections):
            if section == "":
                continue

            section_type = TextType.TEXT if i % 2 == 0 else text_type
            new_nodes.append(TextNode(section, section_type))

    return new_nodes
