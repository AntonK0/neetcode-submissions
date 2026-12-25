# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        """
        cycle can only exist when there are at least 2 nodes

        edge cases:
        - 0 nodes
        - 1 node
        """
        if head is None:
            return False

        if head.next == head:
            return True
        
        if head.next is None:
            return False

        slow_ptr = head.next
        fast_ptr = head.next.next

        while slow_ptr is not None and fast_ptr is not None:
            if slow_ptr == fast_ptr:
                return True
            slow_ptr = slow_ptr.next
            if fast_ptr.next is None:
                return False
            fast_ptr = fast_ptr.next.next

        return False