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
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return
        curr = curr2 = last = head
        while curr2!=None and curr2.next!=None:
            last = curr
            curr = curr.next
            curr2 = curr2.next.next
        print(last.val)
        if curr2!=None:
            last = last.next
        start = last.next
        last.next = None
        start = self.reverseList(start)
        nex1 = head
        nex2 = start
        temp = head
        while nex2!=None:
            nex1 = nex1.next
            nex2 = nex2.next
            start.next = head.next
            head.next = start
            head = nex1
            start = nex2
            print(nex1,nex2)