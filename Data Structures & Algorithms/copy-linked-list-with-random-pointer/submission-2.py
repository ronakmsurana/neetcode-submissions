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
        if head == None: return None
        nhead = Node(head.val)
        temp = head.next
        ntemp = nhead
        d = {head:nhead}
        
        while temp!= None:
            ntemp.next = Node(temp.val)
            d[temp] = ntemp.next
            ntemp = ntemp.next
            temp = temp.next
        ntemp = nhead
        while head!= None:
            if head.random != None:
                d[head].random = d[head.random]
            else:
                d[head].random = None
            head = head.next
        return nhead
