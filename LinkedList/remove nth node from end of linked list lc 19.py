# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode(0, head) # dummy value facilitates easy handling when nth value deleted will be head, otherwise conditions neds to be written to handle it
        slow = fast = dummy
        # _ is not a special Python keyword. It's an ordinary variable name. generally when loop variable value need not be used then instead of for i we write for _ just for cosmetic purpose
        for _ in range(n+1):
            fast = fast.next
        while fast:
            fast = fast.next
            slow = slow.next
        slow.next = slow.next.next
        return dummy.next
        