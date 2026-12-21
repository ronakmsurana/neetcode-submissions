# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        t = 0
        temp = head
        while temp!=None:
            t += 1
            temp = temp.next
        if t-n==0:
            return head.next
        temp = head
        i = 1
        while i < t-n:
            temp = temp.next
            i = i+1
        temp.next = temp.next.next
        return head