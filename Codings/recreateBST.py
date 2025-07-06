class TreeNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

    def print_inorder(self):
        """Print the tree in in-order traversal (sorted order)."""
        if self.left:
            self.left.print_inorder()
        print(self.key, end=" ")
        if self.right:
            self.right.print_inorder()

    def print_tree(self, level=0, label="Root"):
        """Print the tree structure with indentation."""
        print(" " * (4 * level) + f"{label}: {self.key}")
        if self.left:
            self.left.print_tree(level + 1, label="L")
        if self.right:
            self.right.print_tree(level + 1, label="R")


def RecreateBST(A, s, f):
    if s > f:
        return None

    root = TreeNode(A[s])

    # Find the index where right subtree begins (first value ≥ root.key)
    d = s + 1
    while d <= f and A[d] < root.key:
        d += 1

    # Recursively build left and right subtrees
    root.left = RecreateBST(A, s + 1, d - 1)
    root.right = RecreateBST(A, d, f)

    return root


A = [10, 5, 2, 7, 15, 12, 19]
T = RecreateBST(A, 0, len(A) - 1)
T.print_tree()
