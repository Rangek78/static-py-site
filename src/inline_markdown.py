from textnode import TextType, TextNode
import re

def split_nodes_delimiter(old_nodes, delimiter, text_type) -> list[TextNode]:
    split_nodes: list[TextNode] = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT or delimiter.strip() == "":
            split_nodes.append(old_node)
            continue
        split_text: list[str] = old_node.text.split(delimiter)
        if len(split_text) % 2 == 0:
            raise ValueError("invalid markdown syntax")
        for i in range(len(split_text)):
            if split_text[i] == "":
                continue
            if i % 2 != 0:
                split_nodes.append(TextNode(split_text[i], text_type))
            else:
                split_nodes.append(TextNode(split_text[i], TextType.TEXT))
    return split_nodes

def extract_markdown_images(text) -> list[str]:
    match: list[str] = re.findall(r"!\[(.*?)\]\((.*?)\)", text)
    return match

def extract_markdown_links(text) -> list[str]:
    match: list[str] = re.findall(r"(?<!\!)\[(.*?)\]\((.*?)\)", text)
    return match

