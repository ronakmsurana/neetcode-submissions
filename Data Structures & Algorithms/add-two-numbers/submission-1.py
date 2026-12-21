# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        carry = 0
        l3 = ListNode()
        head = l3
        while l1 and l2:
            sum = l1.val + l2.val + carry
            carry = sum//10
            l3.val = sum%10
            l3.next = ListNode()
            prev = l3
            l3 = l3.next
            l1,l2 = l1.next,l2.next
        l = l1 if l1 else (l2 if l2 else None)
        while l:
            sum = l.val + carry
            carry = sum//10
            l3.val = sum%10
            l3.next = ListNode()
            prev = l3
            l3 = l3.next
            l = l.next
        if carry:
            l3.val = carry
        else:
            prev.next = None
        return head