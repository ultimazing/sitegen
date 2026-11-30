import os
import shutil





def copy_tree(src, dst):
    for name in os.listdir(src):
        src_path = os.path.join(src, name)
        dst_path = os.path.join(dst, name)
        if os.path.isfile(src_path):
            shutil.copy(src_path, dst_path)
            print(f"Copying {src_path} -> {dst_path}")
        else:
            os.mkdir(dst_path)
            print(f"Created directory {dst_path}")
            copy_tree(src_path, dst_path)




