# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        curr = ListNode()
        h = curr
        carry = 0
        c1,c2 = l1,l2
        while c1 and c2:
            total = c1.val+c2.val + carry
            carry = total //10
            total = total - carry * 10
            curr.next = ListNode(total)
            curr = curr.next
            c1 = c1.next
            c2 = c2.next
        while c1:
            curr.next = ListNode((c1.val + carry) % 10)
            carry = (c1.val + carry) //10
            curr = curr.next
            c1 =c1.next
        while c2:
            curr.next = ListNode((c2.val + carry) % 10)
            carry = (c2.val + carry) //10
            curr = curr.next
            c2 =c2.next
        if carry:
            curr.next = ListNode(carry)
        return h.next


