# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # need to remember height
        self.isBalanced = True

        def dfs(node): # returns the height of the node
            if node is None:
                return 0
            left = dfs(node.left)
            right = dfs(node.right)

            if (left - right) not in [-1, 0, 1]:
                self.isBalanced = False
            return 1 + max(left, right)
        
        dfs(root)

        return self.isBalanced

