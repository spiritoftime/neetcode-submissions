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
        hm = {}
        curr = head
        if curr is  None:return None

        # copy all node via next first
        while curr is not None:
            hm[curr] = Node(curr.val)
            curr = curr.next
        # copy all next pointer
        curr = head
        while curr is not None:
            hm[curr].next = hm.get(curr.next)
            hm[curr].random = hm.get(curr.random)

            curr = curr.next

        return hm[head]