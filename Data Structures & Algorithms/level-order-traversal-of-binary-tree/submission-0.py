# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # bfs 
        # edge cases, may not be complete or full tree
        if root is None:
            return []
        ret_list = []
        queue = []

        queue.append(root)

        while queue:
            node_list = []
            sublist = []
            for _ in range(len(queue)):
                node = queue.pop(0)
                node_list.append(node)
            
            for node in node_list:
                sublist.append(node.val)
            ret_list.append(sublist)
            for node in node_list:
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        
        return ret_list
            