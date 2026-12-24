# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        p1 = head
        p2 = head.next

        while n > 0 and p2:
            p2 = p2.next
            n -= 1
        
        if n > 0:
            return head.next
        
        while p2:
            p2 = p2.next
            p1 = p1.next
        
        p1.next = p1.next.next
        return head
