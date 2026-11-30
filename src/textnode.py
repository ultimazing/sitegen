from enum import Enum
from htmlnode import LeafNode


class TextType(Enum):
    TEXT = "text"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"

class TextNode:
    def __init__(self, text, text_type, url=None):
        self.text = text
        self.text_type = text_type
        self.url = url
    
    def __eq__(self, other):
        return self.text == other.text and self.text_type == other.text_type and self.url == other.url

    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"                     


def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    if text_node.text_type == TextType.TEXT:
        return LeafNode(None, f"{text_node.text}")
    elif text_node.text_type == TextType.BOLD:
        return LeafNode("b", f"{text_node.text}")
    elif text_node.text_type == TextType.ITALIC:
        return LeafNode("i", f"{text_node.text}")
    elif text_node.text_type == TextType.CODE:
        return LeafNode("code", f"{text_node.text}")
    elif text_node.text_type == TextType.LINK:
        return LeafNode("a", f"{text_node.text}", {"href" : f"{text_node.url}"})
    elif text_node.text_type == TextType.IMAGE:
        return LeafNode("img", "", {"src" : f"{text_node.url}", "alt" : f"{text_node.text}"}) 
    else:
        raise Exception("Incorrect text type")