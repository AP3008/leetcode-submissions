# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        # Just a bfs, so use a queue for exploration. And that we explore last is the one that we add to the list since it will be the right most node. 
        # left -> root -> right

        if not root: return []
        q = deque([root]) 
        res = []
        while q:
            tmp = None
            for _ in range(len(q)):
                node = q.popleft()
                if node.left: 
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
                tmp = node
            res.append(tmp.val)
        return res  
                




        
