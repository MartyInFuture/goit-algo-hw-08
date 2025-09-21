import os, sys
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from three.bst import Node
from three.shared import find_min


if __name__ == "__main__":
    root = Node(20)
    root.left = Node(10)
    root.right = Node(30)
    root.left.left = Node(5)
    root.left.right = Node(15)

    print("Мінімальне значення у двійковому дереві:", find_min(root))