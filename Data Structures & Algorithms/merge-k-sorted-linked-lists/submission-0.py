# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None: return list2
        if list2 is None: return list1
        if list1.val < list2.val:
            list3 = list1 
            list1 = list1.next
        else:
            list3 = list2
            list2 = list2.next
        head = list3
        while list1 and list2:
            if list1.val < list2.val:
                list3.next = list1 
                list1 = list1.next
            else:
                list3.next = list2
                list2 = list2.next
            list3 = list3.next
        if list1:
            list3.next = list1 
        if list2:
            list3.next = list2
        return head
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None
        k = len(lists)
        while k > 1:
            newlist = []
            for i in range(0,k-1,2):
                if lists[i] and lists[i+1]:
                    newlist.append(self.mergeTwoLists(lists[i],lists[i+1]))
                elif lists[i]:
                    newlist.append(lists[i])
                else:
                    newlist.append(lists[i+1])
            if k%2 == 1:
                newlist.append(lists[-1])
            lists = newlist
            k = len(lists)
        return lists[0]



