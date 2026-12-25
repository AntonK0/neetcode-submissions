# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        a -> b -> c

        edge case:
        - 1 element
        - 0 element
        """
        if not head:
            return None

        if head.next == None:
            return head

        prev_ptr = None
        curr_ptr = head
        next_ptr = head.next

        while curr_ptr != None:
            curr_ptr.next = prev_ptr
            prev_ptr = curr_ptr
            curr_ptr = next_ptr
            if next_ptr is not None:
                next_ptr = next_ptr.next
            
        head = prev_ptr
        return head