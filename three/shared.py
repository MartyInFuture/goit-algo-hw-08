def find_min(root):
    if root is None:
        return None
    cur = root

    while cur.left:
        cur = cur.left
    return cur.key


def sum_tree(root):
    if root is None:
        return 0
    return root.key + sum_tree(root.left) + sum_tree(root.right)