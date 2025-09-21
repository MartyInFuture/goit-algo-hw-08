import os, sys
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from three.avl import insert, AvlNode
from three.shared import sum_tree


if __name__ == "__main__":
    root = None
    for x in [20, 10, 30, 5, 15, 25, 40, 2, 7]:
        root = insert(root, x)

    print("Сума всіх значень у дереві:", sum_tree(root))