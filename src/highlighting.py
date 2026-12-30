from pygments.lexers import get_lexer_by_name
from pygments.token import Comment, Keyword, Name, Number, String

from htmlnode import HTMLNode, LeafNode, ParentNode

LANGUAGES = {"python", "go", "c", "html"}

# Match specific tokens before their parents, e.g. #include before comments.
STYLES = {
    Comment.Preproc: "keyword",
    Comment.PreprocFile: "string",
    Comment: "comment",
    Keyword: "keyword",
    Name.Tag: "keyword",
    Name.Function: "function",
    Name.Builtin: "function",
    Name.Attribute: "attribute",
    Number: "number",
    String: "string",
}


def code_node(text: str, language: str) -> HTMLNode:
    if language not in LANGUAGES:
        return LeafNode("code", text)

    # Keep the original whitespace and let LeafNode escape every token once.
    lexer = get_lexer_by_name(language)
    children = []
    for _, token, value in lexer.get_tokens_unprocessed(text):
        style = next((name for kind, name in STYLES.items() if token in kind), None)
        if style:
            children.append(LeafNode("span", value, {"class": f"tok-{style}"}))
        else:
            children.append(LeafNode(None, value))
    return ParentNode("code", children, {"class": f"language-{language}"})
