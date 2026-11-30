import unittest
from generate_page import extract_title

class TestTextNode(unittest.TestCase):
    def test_extract_title_one_line(self):
        markdown = "# Hello"
        self.assertEqual("Hello", extract_title(markdown))

    def test_extract_title_two_lines(self):
        markdown = "Intro\n# Title"
        self.assertEqual("Title", extract_title(markdown))

    def test_extract_title_one_error(self):
        markdown = "## Sub"
        with self.assertRaises(Exception):
            extract_title(markdown)