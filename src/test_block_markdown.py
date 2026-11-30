import unittest
from block_markdown import markdown_to_blocks, block_to_block_type, markdown_to_html_node
from block_markdown import BlockType

class TestTextNode(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )        
    
    def test_block_to_blocktype_heading(self):
        block = "#### This is a heading"
        self.assertEqual(
            block_to_block_type(block), BlockType.HEADING
        )

    def test_block_to_blocktype_ul(self):
        block = "- This is the first list item in a list block\n- This is a list item\n- This is another list item"
        self.assertEqual(
            block_to_block_type(block), BlockType.UNORDERED_LIST
        )    

    def test_block_to_blocktype_par(self):
        block = "This is a paragraph of text. It has some **bold** and _italic_ words inside of it."
        self.assertEqual(
            block_to_block_type(block), BlockType.PARAGRAPH
        )
    
    def test_block_to_blocktype_quote(self):
        block = "> This is a block quote.\n> It can span multiple lines."
        self.assertEqual(
            block_to_block_type(block), BlockType.QUOTE
        )

    def test_block_to_blocktype_ol(self):
        block = "1. Bird\n2. McHale\n3. Parish"
        self.assertEqual(
            block_to_block_type(block), BlockType.ORDERED_LIST
        )     


    def test_markdown_to_html_node_paragraph(self):
        markdown = "This is **bolded** paragraph\ntext and a p\ntag here"
        node = markdown_to_html_node(markdown)
        html = node.to_html()
        self.assertEqual(
            html, "<div><p>This is <b>bolded</b> paragraph text and a p tag here</p></div>"
        )    

    def test_markdown_to_html_node_heading(self):
        markdown = """
# The **iron** forge

### Smelting _basics_

###### Trace minerals
"""
        node = markdown_to_html_node(markdown)
        html = node.to_html()
        self.assertEqual(
            html, "<div><h1>The <b>iron</b> forge</h1><h3>Smelting <i>basics</i></h3><h6>Trace minerals</h6></div>"
        )

    def test_markdown_to_html_node_quote(self):
        markdown = """
> The forge burns hottest
> just before **dawn**
"""
        node = markdown_to_html_node(markdown)
        html = node.to_html()
        self.assertEqual(
            html, "<div><blockquote>The forge burns hottest just before <b>dawn</b></blockquote></div>"
        )

    def test_markdown_to_html_node_unordered_list(self):
        markdown = """
- Iron ore
- **Coal**
- Limestone
"""
        node = markdown_to_html_node(markdown)
        html = node.to_html()
        self.assertEqual(
            html, "<div><ul><li>Iron ore</li><li><b>Coal</b></li><li>Limestone</li></ul></div>"
        )

    def test_markdown_to_html_node_ordered_list(self):
        markdown = """
1. Crush the ore
2. Heat the **furnace**
3. Pour the metal
"""
        node = markdown_to_html_node(markdown)
        html = node.to_html()
        self.assertEqual(
            html, "<div><ol><li>Crush the ore</li><li>Heat the <b>furnace</b></li><li>Pour the metal</li></ol></div>"
        )

def test_markdown_to_html_node_code(self):
    md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

    node = markdown_to_html_node(md)
    html = node.to_html()
    self.assertEqual(
        html,
        "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
    )
    


        
