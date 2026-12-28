import os

from block_markdown import markdown_to_html_node


def extract_title(markdown: str) -> str:

    lines = markdown.splitlines()

    for line in lines:
        if line.startswith("# "):
            title = line.removeprefix("# ").strip()
            if title:
                return title

    raise ValueError("No H1 title found")


def generate_page(from_path: str, template_path: str, dest_path: str) -> None:
    print(
        f"Generating page to: {dest_path} from input: {from_path} and template: {template_path}"
    )

    with open(from_path, "r", encoding="utf-8") as file:
        markdown = file.read()

    with open(template_path, "r", encoding="utf-8") as file:
        template = file.read()

    title = extract_title(markdown)
    html = markdown_to_html_node(markdown).to_html()

    page = template.replace("{{ Title }}", title).replace("{{ Content }}", html)

    directory_path = os.path.dirname(dest_path)

    if directory_path:
        os.makedirs(directory_path, exist_ok=True)

    with open(dest_path, "w", encoding="utf-8") as file:
        file.write(page)
