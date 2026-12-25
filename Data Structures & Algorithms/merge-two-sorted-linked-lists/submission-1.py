# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        """
        edge cases:
        - both empty
        - one empty
        - both only 1 element
        - one has 1 element
        - different lengths
        """

        ptr1 = list1
        ptr2 = list2
        curr_ptr = None

        if ptr1 is None and ptr2 is None:
            return None
        if ptr1 is None:
            return ptr2
        if ptr2 is None:
            return ptr1

        # determine which is the head
        if ptr1.val <= ptr2.val:
            head = ptr1
            curr_ptr = ptr1
            ptr1 = ptr1.next
        else:
            head = ptr2
            curr_ptr = ptr2
            ptr2 = ptr2.next

        # normal loop
        while ptr1 is not None and ptr2 is not None:
            if ptr1.val <= ptr2.val:
                curr_ptr.next = ptr1
                ptr1 = ptr1.next
                curr_ptr = curr_ptr.next
            else:
                curr_ptr.next = ptr2
                ptr2 = ptr2.next
                curr_ptr = curr_ptr.next

        # if one is None, add the other to the end of the list
        if ptr1 is None:
            curr_ptr.next = ptr2
        if ptr2 is None:
            curr_ptr.next = ptr1

        return head
