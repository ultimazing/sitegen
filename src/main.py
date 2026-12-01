import os
import shutil
import sys
from copystatic import copy_tree
from generate_page import extract_title, generate_page, generate_pages_recursive

def main():
    if os.path.exists("docs"):
        for entry in os.listdir("docs"):
            full_path = os.path.join("docs", entry)
            if os.path.isfile(full_path):
                os.remove(full_path)
            else:
                shutil.rmtree(full_path)
    else:
        os.mkdir("docs")
    copy_tree("static", "docs")
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    else:
        basepath = "/"
    generate_pages_recursive("content", "template.html", "docs", basepath)

main()