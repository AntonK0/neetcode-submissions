"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        """
        2 passes, first pass to create the nodes and next, second pass to connect the random
        hashmap to store which node with which node

        edge cases
        - 0 elements
        - 1 elements
        """
        if head is None:
            return None

        hashmap = {}

        copy_head = None
        curr = head
        
        # first pass to create the nodes
        while curr is not None:
            copy_node = Node(curr.val)
            hashmap[curr] = copy_node
            if curr == head:
                copy_head = copy_node
            curr = curr.next

        # second pass
        curr = head
        while curr is not None:
            copy_node = hashmap.get(curr)
            next_node = hashmap.get(curr.next)
            random_node = hashmap.get(curr.random)
            copy_node.next = next_node
            copy_node.random = random_node
            curr = curr.next
        
        return copy_head
        