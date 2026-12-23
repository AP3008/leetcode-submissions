# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        # since it is a bst we just search for the first node and which p and q diverge paths. So if we are at root, and both are greater than root, we search the right child of root, and vice versa for left. If they diverge we return that node. 

        if not root: return root
        if q.val > root.val and p.val > root.val: return self.lowestCommonAncestor(root.right, p,q)
        elif q.val < root.val and p.val < root.val: return self.lowestCommonAncestor(root.left, p,q)
        else: return root 