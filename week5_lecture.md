# Week 5

## Heaps

- Complete Bynary Tree
- Maintains data so min/max is easily accessed.
- Dynamic

## BST

- Not Complete
- Dynamic
- Insert Order is effecting shape
- Deletion
  - No children: just delete
  - One Child: Shift Up
  - Two Child: Replace with successor (Go Right and Leftmost)/predecessor (Go Left and rightmost)

## RBT

- The root is always black
- Can't have double red nodes
- Black-height rule: from any nodes, all paths have the same black-height
- Insertion
  - Insert red only
  - RB-repair:
    - uncle and parent are different color
      - unbent -> get straight line -> pulling -> recolor
    - uncle and parent are the same color
      - recolor all the way up
- Black-height=> count black node (including NIL node)
- Height of the tree => count the height (not including NIL node)

## MergeSort vs. Dynamic Structure (Build BST + Inorder which sort the nodes)

- MergeSort => O(nlogn) everytime the new node added and have to resort again
- BST + Inorder => O(nlogn) for builidng BST then O(logn) for insertion and O(n) for Inorder traversal

## Problem 2

BST Verification = > left children less than root and right children greater than root, then Each children is a BST

```
VerifyBST(T)
    If T = null
        return True
    Else if VeifyBST(T.left) and VerifyBST(T.right)
        if T.right != null
            if T.right.key < T.key OR Find_Min(T.right) < T.key //Should be bigger
                    Return False
            if T.left != null
                if T.left.key > T.key OR Find_Max(T.left) > T.key //Should be smaller
                    Return False
            return True
    else
        return False
```
## Problem 3
- The max of BST is not always a leaf, it is the rightmost node
- FindMax, let x is root then keep going until x.right is not nil

```
FindMax(T)
    x = T
    while x.right != NIL
        x = x.right
    return x

FindMin(T)
    x = T
    while x.left != NIL
        x = x.left
    return x
```
Runtime: O(h)

Finding Successor => Go right and leftmost
what if there is no right children? start from root to that node, return the closest value
```
Successor(T,x)
    if x.right != NIL
        return FindMin(x.right)
    y = T
    while y != x
        if y.key > x.key
            success = y
            y = y.left
        else
            y = y.right
    return success
```
Runtime: O(h)

## Problem 4
The order that you insert the elements effects the tree height.
- If want the smallest height => root must be median then recurse all the way down
- There are many ways to insert a tree
- If we insert 1...n in increasing order, the tree height will be n
    - worst case runtime: O(n^2)
    - number of comparison = 1 + 2 + 3 + ... + (n-1)
- If we insert the keys in random order:
    - expected runtime: O(nlogn)
    - expected height: h=O(logn)
- Relationship between RB tree and general Tree
    - If you want the shortest path 
        - Red black tree can be all blacks - need to be completely tree because each path have to have the same black-height
        - if blackheight = b, the shortest tree height is b-1
    - If you want the longest black height=> Black and Red alternate
        - black height = b, and tree hiehgt h = 2b-1
    - In summary the actual height of an RB tree is less than twice the black height

## Problem 5
Inorder Procedure
```
Inorder(T)
    if T != NIL
        inorder(T.left)
        Print T.key
        Inorder(T.right)
```
Recurrence: T(n) = T(L_n) + T(R_n) + c, where L_n = number of node on the left = K, R_n = number of node on the right = m
Goal: T(n) <= dn
Assume: T(L_n) <= dK, T(R_n)  <= dm
Substitute: T(n) = T(L_n) + T(R_n) + c <=  dK + dm + c = d(K+m) + c = d(n-1) + c = dn-d +c <=  dn as long as d >= c
```
Preorder(T)
    if T != NIL
        Print T.key
        inorder(T.left)
        Inorder(T.right)

Posteorder(T)
    if T != NIL
        inorder(T.left)
        Inorder(T.right)
        Print T.key
```
Recurrence is the same as Inorder => O(n)
Can you reconstruct the tree?
Preorder: root | left_tree (the smaller ones) | right_tree (the greater ones)

## Problem 6
Delete for minimum of the tree
```
Delete-min(T)
    if T.left = NIL
        if T.right = NIL
            return NIL
        T.right.parent = NIL
        return T.right
    else 
        x = T.left
        while x.left != NIL
            x = x.left
        if x.right = NIL
            x.parent.left = NIL
        else
            x.parent.left = x.right
            x.right.parent = x.parent
        return T
```

## Problem 7
```
FindDepth(x)
    if x.parent = NIL
        return 0
    else
        return 1 + FindDepth(x.parent)
```
Do rotation change the black height? 
    -> No
When dows a re-coloring change the black height of the tree?
    -> when re-colring up til the root is red which is invalid

## Problem 10
- if both children are black, the black height of the children is b-1
- if the root have a blackhieght of b 
    - from the black node perspective: b-1
    - from the red node perspective: b
- balance must be close enough for the tree height to be logarithmic
- RBT can be really inbalanced.
- we can guarantee that RBT is never too inbalance. (one branch never twice as long as the other branch)
- If the black height is b => 
    - the minimum number of nodes in the tree is 2^b - 1
    - the shortest pash is b-1
- the max number of nodes in a RBT is at most
    - longest path 2b-1
    - max # of nodes 2^2b - 1
- if b = 3, number of nodes is 7 <= 2^b - 1 <= 63
- the point of RBT is to keeps the tree height at O(logn) which means one path never twice as long as the other. 
- In order to make sure something is never twice more than the other => using colors
- If the black height is 3 the smallest number of nodes will be 2^b - 1 (all blacks)

## Problem 12
- Insert Recursive
```
TREE-INSERT(T,z)
    if T is NIL
        return z
    else
        if z.key < T.key
            T.left = TREE-INSERT(T.left,z)
            T.left.parent = T
        else 
            T.right = TREE-INSERT(T.right,z)
            T.right.parent = T
        return T
```
runtime: O(h) same as iterative method
if RBT: runtime will be O(logn)

## Problem 13
An AVL tree is also a balanced-tree. The different of between left and right branch is one. Its quite restrictive.
- Empty tree => height = -1
- One node tree => height = 0
- If not AVL TREE return -2
```
isAVL(T)
    if T = NIL
        return -1
    a = isAVL(T.left)
    b = isAVL(T.right)
    if (a = -2 OR b = -2 OR |a-b| > 1)
        reurn -2
    else return max(a,b) + 1
``` 
runtime: same as inorder => O(n)
