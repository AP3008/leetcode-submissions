# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        # Look for the root in inorder. First element of preorder is the root of the entire tree so we can use .index() to get the index in inorder of the root. In inorder every element before the root is on the left side of the tree. and the opposite for 
        # Preorder: root, left, right
        # inorder: left, root, right
        if not preorder or not inorder: return None
        root = TreeNode(preorder[0])
        idx = inorder.index(preorder[0])
        # exclude the current root, and use the following value until idx elements.
        root.left = self.buildTree(preorder[1:idx+1], inorder[:idx])
        root.right = self.buildTree(preorder[idx+1:], inorder[idx+1:])
        return root



        