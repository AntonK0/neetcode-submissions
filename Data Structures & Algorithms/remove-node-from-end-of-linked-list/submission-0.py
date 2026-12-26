# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        """
        two ptr, spaced n apart, when the end ptr = none, other point is at the nth last
        need another ptr for prev

        edge case
        - only 1 element
        - removed the head node
        """
        # n will equal 1
        if head.next is None:
            return None

        fast_ptr = head
        slow_ptr = head
        prev_ptr = None

        for _ in range(n):
            fast_ptr = fast_ptr.next

        while fast_ptr is not None:
            fast_ptr = fast_ptr.next
            prev_ptr = slow_ptr
            slow_ptr = slow_ptr.next

        # removed head node
        if slow_ptr == head:
            head = slow_ptr.next
            slow_ptr.next = None

        else:
            prev_ptr.next = slow_ptr.next
            slow_ptr.next = None

        return head
        