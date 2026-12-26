# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        0, 1, 2, 3, 4, 5
        0, 1, 2, 3, 4, 5
        0, 5, 1, 4, 2, 3
        0, 1, 2, 3, 4
        0, 4, 1, 3, 2

        edge cases
        - size 1


        """
        if head.next is None:
            return

        slow_ptr = head
        fast_ptr = head.next

        while fast_ptr is not None and fast_ptr.next is not None:
            slow_ptr = slow_ptr.next
            fast_ptr = fast_ptr.next.next
        
        # slow_ptr at half way, now I need to reverse
        
        prev_ptr = None
        curr_ptr = slow_ptr.next
        slow_ptr.next = None

        head2 = None

        if curr_ptr.next is None:
            head2 = curr_ptr
        else:
            while curr_ptr is not None:
                next_ptr = curr_ptr.next
                curr_ptr.next = prev_ptr
                prev_ptr = curr_ptr
                curr_ptr = next_ptr
            head2 = prev_ptr

        # second half is reversed

        curr1 = head.next
        curr2 = head2
        curr = head

        while curr1 is not None:
            curr.next = curr2
            curr2 = curr2.next
            curr = curr.next
            curr.next = curr1
            curr1 = curr1.next
            curr = curr.next

        if curr2 is not None:
            curr.next = curr2

        return
