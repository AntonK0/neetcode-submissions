# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        lowest = None

        def dfs(node):
            nonlocal lowest
            if node is None:
                return False
            else:
                left = dfs(node.left)
                right = dfs(node.right)
                curr = (node == p) or (node == q)

                # 2 of the 3 must be true
                valid = (left + right + curr) >= 2

                if valid and lowest is None:
                    lowest = node
                return left or right or curr

        dfs(root)

        return lowest
