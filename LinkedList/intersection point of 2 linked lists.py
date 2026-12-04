# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        list1 = headA
        list2 = headB
        while list1 is not list2:
            list1 = headB if list1 is None else list1.next
            list2 = headA if list2 is None else list2.next
        return list1

# logic for switching lists between both pointers after one reaches none
# total traversal of both pointers looks as below before meeting at intersection point
#  Pointer a travels: A_unique + Shared + B_unique
#  Pointer b travels: B_unique + Shared + A_unique
#  so total traversal of both pointers are equal before meeting at intersection or None together