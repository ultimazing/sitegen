from enum import Enum
from htmlnode import HTMLNode, LeafNode, ParentNode
from textnode import text_node_to_html_node, TextNode, TextType
from inline_markdown import text_to_textnodes

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"




def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")
    result = []
    for block in blocks:
        stripped_block = block.strip()
        if stripped_block == "":
            continue
        result.append(stripped_block)
    return result

def block_to_block_type(block):
    if block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE
    elif block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    elif block.startswith(">"):
        lines = block.split("\n")
        for line in lines:
            if not line.startswith(">"):
                return BlockType.PARAGRAPH
            else:
                continue 
        return BlockType.QUOTE
    elif block.startswith("- "):
        lines = block.split("\n")
        for line in lines:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH
            else:
                continue
        return BlockType.UNORDERED_LIST        
    elif block.startswith("1. "):
        lines = block.split("\n")
        for i in range(len(lines)):
            if not lines[i].startswith(f"{i + 1}. "):
                return BlockType.PARAGRAPH
            else:
                continue
        return BlockType.ORDERED_LIST
    else:
        return BlockType.PARAGRAPH

def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    children = []
    for text_node in text_nodes:
        children.append(text_node_to_html_node(text_node))
    return children
    
def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    result = []
    for block in blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.PARAGRAPH:
            new_node = ParentNode("p", text_to_children(" ".join(block.split())))
            result.append(new_node)
        elif block_type == BlockType.HEADING:
            heading_number = len(block.split(" ", maxsplit=1)[0])
            text_starting_index = heading_number + 1
            new_node = ParentNode(f"h{heading_number}", text_to_children(" ".join(block[text_starting_index:].split())))
            result.append(new_node)
        elif block_type == BlockType.QUOTE:
            lines = block.split("\n")
            cleaned_lines = []
            for line in lines:
                new_line = line.removeprefix(">").lstrip()
                cleaned_lines.append(new_line)
            new_string = " ".join(cleaned_lines)            
            new_node = ParentNode("blockquote", text_to_children(new_string))
            result.append(new_node)
        elif block_type == BlockType.UNORDERED_LIST:
            lines = block.split("\n")
            li_nodes = []
            for line in lines:
                new_line = line.removeprefix("-").lstrip()
                li_node = ParentNode("li", text_to_children(new_line))
                li_nodes.append(li_node)
            new_node = ParentNode("ul", li_nodes)
            result.append(new_node)
        elif block_type == BlockType.ORDERED_LIST:
            lines = block.split("\n")
            li_nodes = []
            for line in lines:
                li_text = line.split(". ", maxsplit=1)[1]
                li_node = ParentNode("li", text_to_children(li_text))
                li_nodes.append(li_node)
            new_node = ParentNode("ol", li_nodes)
            result.append(new_node)
        elif block_type == BlockType.CODE:
            fence_strip = block[4:-3]
            code_node = ParentNode("code", [text_node_to_html_node(TextNode(fence_strip, TextType.TEXT))])
            new_node = ParentNode("pre", [code_node])
            result.append(new_node)
    return ParentNode("div", result)