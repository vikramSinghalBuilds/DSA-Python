# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head
        temp = head
        prev = None
        while(temp is not None):
            curNxt = temp.next
            temp.next = prev
            prev=temp
            temp=curNxt
        head = prev
        return head