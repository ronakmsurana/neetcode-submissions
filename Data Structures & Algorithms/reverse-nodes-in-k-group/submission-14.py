# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        prev = None
        while curr!= None:
            nex = curr.next
            curr.next = prev
            prev = curr
            curr = nex 
        return prev
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        recenthead = head
        lasttail = None
        c = 1
        curr = head
        nex = None
        while curr!= None:
            nex = curr.next
            if c == 1:
                recenthead = curr
            elif c == k:
                curr.next = None
                reveresedhead = self.reverseList(recenthead)
                if lasttail:
                    lasttail.next = reveresedhead
                else:
                    head = reveresedhead
                lasttail = recenthead
                lasttail.next = nex
                c = 0
            curr = nex
            c+=1
        return head

