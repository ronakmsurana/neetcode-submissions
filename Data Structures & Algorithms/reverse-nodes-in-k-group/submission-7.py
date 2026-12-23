# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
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
                
                # reverse the list
                currr = recenthead
                prev = None
                while currr!= None:
                    nexx = currr.next
                    currr.next = prev
                    prev = currr
                    currr = nexx
                reveresedhead = prev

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

