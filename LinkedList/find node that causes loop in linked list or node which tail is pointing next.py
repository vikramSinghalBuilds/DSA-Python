# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        #phase 1 detect cycle
        fast = slow = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if fast is slow:
                # phase 2 find node that causes cycle
                slow = head
                while slow is not fast:
                    slow = slow.next
                    fast = fast.next
                return slow
        return None

#Logic for phase 2 working
# • Let L be the distance from head to the cycle's starting node.
# • Let K be the distance from the cycle's start to the meeting point.
# • Let C be the total length of the cycle.
# • When they meet, slow has traveled L + K steps, and fast has traveled 2(L + K) steps.
# • The difference in their distances must be a multiple of the cycle length: L + K = nC, which rearranges to L = nC - K.
# • This means the distance from head to the cycle start (L) equals the remaining distance around the loop from the meeting point back to the cycle start (nC - K).