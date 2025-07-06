from itertools import permutations


class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def insert_bst(root, val):
    if not root:
        return TreeNode(val)
    if val < root.val:
        root.left = insert_bst(root.left, val)
    else:
        root.right = insert_bst(root.right, val)
    return root


def same_structure(t1, t2):
    if not t1 and not t2:
        return True
    if t1 and t2:
        return same_structure(t1.left, t2.left) and same_structure(t1.right, t2.right)
    return False


def build_balanced_bst(values):
    if not values:
        return None
    mid = len(values) // 2
    root = TreeNode(values[mid])
    root.left = build_balanced_bst(values[:mid])
    root.right = build_balanced_bst(values[mid + 1 :])
    return root


reference_bst = build_balanced_bst([1, 2, 3, 4, 5, 6, 7])

valid_permutations = []
for perm in permutations([1, 2, 3, 4, 5, 6, 7]):
    tree = None
    for val in perm:
        tree = insert_bst(tree, val)
    if same_structure(tree, reference_bst):
        valid_permutations.append(perm)

# Output the results
print(f"Total valid permutations: {len(valid_permutations)}")
for perm in valid_permutations:
    print(perm)
