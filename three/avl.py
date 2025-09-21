from .bst import Node

class AvlNode(Node):
    def __init__(self, key):
        super().__init__(key)
        self.height = 1

def height(node: AvlNode) -> int:
    return node.height if node else 0

def update_height(node: AvlNode) -> None:
    node.height = 1 + max(height(node.left), height(node.right))

def get_balance(node: Node) -> int:
    return height(node.left) - height(node.right) if node else 0

def rotate_right(y: Node) -> Node:
    x = y.left
    T2 = x.right

    x.right = y
    y.left = T2

    update_height(y)
    update_height(x)
    return x

def rotate_left(x: AvlNode) -> AvlNode:
    y = x.right
    T2 = y.left

    y.left = x
    x.right = T2

    update_height(x)
    update_height(y)
    return y

def insert(root: AvlNode, key: int) -> AvlNode:
    if root is None:
        return AvlNode(key)
    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    else:
        return root 

    update_height(root)

    balance = get_balance(root)

    if balance > 1 and key < root.left.key:
        return rotate_right(root)

    if balance < -1 and key > root.right.key:
        return rotate_left(root)

    if balance > 1 and key > root.left.key:
        root.left = rotate_left(root.left)
        return rotate_right(root)

    if balance < -1 and key < root.right.key:
        root.right = rotate_right(root.right)
        return rotate_left(root)

    return root