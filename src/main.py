import os
import shutil
from copystatic import copy_tree
from generate_page import extract_title, generate_page, generate_pages_recursive

def main():
    if os.path.exists("public"):
        for entry in os.listdir("public"):
            full_path = os.path.join("public", entry)
            if os.path.isfile(full_path):
                os.remove(full_path)
            else:
                shutil.rmtree(full_path)
    else:
        os.mkdir("public")
    copy_tree("static", "public")
    generate_pages_recursive("content", "template.html", "public")

main()