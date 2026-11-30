import re
from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_list = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_list.append(old_node)
        else:
            if delimiter not in old_node.text:
                new_list.append(old_node)
            else:
                if len(old_node.text.split(delimiter)) % 2 == 0:
                    raise Exception("There is only one delimiter in the text node. Can't extract an inline element.")
                else:
                    result = []
                    split_node = old_node.text.split(delimiter)
                    result.append(TextNode(f"{split_node[0]}", TextType.TEXT))
                    for i in range(1, len(split_node)):
                        if i % 2 == 1:
                            result.append(TextNode(split_node[i], text_type))
                        else:
                            result.append(TextNode(f"{split_node[i]}", TextType.TEXT))
                    new_list.extend(result)
    return new_list

def extract_markdown_images(text):
    matches = re.findall(r"!\[(.*?)\]\((.*?)\)", text)
    return matches

def extract_markdown_links(text):
    matches = re.findall(r"(?<!!)\[(.*?)\]\((.*?)\)", text)
    return matches

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_list = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_list.append(old_node)
        else:        
            if old_node.text == "":
                continue
            if extract_markdown_images(old_node.text) == []:
                new_list.append(old_node)
            else:
                result = []
                image = extract_markdown_images(old_node.text)[0]
                image_alt = image[0]
                image_link = image[1]
                sections = old_node.text.split(f"![{image_alt}]({image_link})", 1)
                if sections[0] != "":
                    result.append(TextNode(sections[0], TextType.TEXT))
                result.append(TextNode(image_alt, TextType.IMAGE, image_link))
                if sections[1] != "":
                    result.extend(split_nodes_image([TextNode(sections[1], TextType.TEXT)]))
                new_list.extend(result)
    return new_list    

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_list = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_list.append(old_node)
        else:        
            if old_node.text == "":
                continue
            if extract_markdown_links(old_node.text) == []:
                new_list.append(old_node)
            else:
                result = []
                link = extract_markdown_links(old_node.text)[0]
                anchor = link[0]
                hyperlink = link[1]
                sections = old_node.text.split(f"[{anchor}]({hyperlink})", 1)
                if sections[0] != "":
                    result.append(TextNode(sections[0], TextType.TEXT))
                result.append(TextNode(anchor, TextType.LINK, hyperlink))
                if sections[1] != "":
                    result.extend(split_nodes_link([TextNode(sections[1], TextType.TEXT)]))
                new_list.extend(result)
    return new_list
    
def text_to_textnodes(text):
    textnode_to_work_with = TextNode(text, TextType.TEXT)
    result = split_nodes_delimiter([textnode_to_work_with], "**", TextType.BOLD)
    result = split_nodes_delimiter(result, "_", TextType.ITALIC)
    result = split_nodes_delimiter(result, "`", TextType.CODE)
    result = split_nodes_image(result)
    result = split_nodes_link(result)
    return result


            


