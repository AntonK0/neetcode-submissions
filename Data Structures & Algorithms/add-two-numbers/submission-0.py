# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        """
        999 + 999 = 1998
        
        edge cases:
        - carry 
        - numbers are different lengths
        
        add two value, create node, give carry flag if carry
        """

        p1 = l1
        p2 = l2

        dummy_node = ListNode()

        curr = dummy_node
        carry = 0

        # create node for next
        # add value
        # curr.next = next node

        while p1 is not None and p2 is not None:
            value = p1.val + p2.val + carry
            if value > 9:
                carry = 1 # since valid values are only 0 - 9
                value = value - 10
            else:
                carry = 0
            next_node = ListNode(value)
            curr.next = next_node
            curr = curr.next
            p1 = p1.next
            p2 = p2.next

        # if p1 is none
        if p1 is None:
            # p2 still has entries
            while p2 is not None:
                value = p2.val + carry
                if value > 9:
                    carry = 1
                    value = value - 10
                else:
                    carry = 0
                next_node = ListNode(value)
                curr.next = next_node
                curr = curr.next
                p2 = p2.next

        # if p2 is none
        if p2 is None:
            # p1 still has entries
            while p1 is not None:
                value = p1.val + carry
                if value > 9:
                    carry = 1
                    value = value - 10
                else:
                    carry = 0
                next_node = ListNode(value)
                curr.next = next_node
                curr = curr.next
                p1 = p1.next

        # if carry != 0
        if carry != 0:
            next_node = ListNode(carry)
            curr.next = next_node

        return dummy_node.next
