# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # Since this is not a BST we can have good nodes on both left to right. We can treat this as a BFS problem with recursion and we pass in a path set, that return 1 + rec. call(left) + rec. call(right) if the node is good other wise we return 0. Since we are looking for the largest we don't actually need a path set but the largest node seen at this point. 
        # Root is always good, 

        
        def bfs(node, largest):
            if not node: return 0 
            if largest > node.val:
                # node is bad
                return bfs(node.left, largest) + bfs(node.right, largest)
            else:
                return 1 + bfs(node.left, node.val) + bfs(node.right, node.val) 
        
        return bfs(root, root.val)
