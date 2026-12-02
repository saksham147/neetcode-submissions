# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        l1 = []

        def dfs(r, depth):
            if not r:
                return None
            
            if depth == len(l1):
                l1.append(r.val)
            dfs(r.right, depth + 1)
            dfs(r.left, depth + 1)

            return True
    
        dfs(root, 0)

        return l1