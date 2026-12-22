# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        fast, slow = head, head
        # Find midpoint
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        # Break up midpoint
        temp = slow.next
        slow.next = None

        first, second = head, temp        
        
        # Reverse second
        curr, prev = second, None
        while curr:
            temp = curr.next
            curr.next = prev
            curr, prev = temp, curr
        
        second = prev
        # Merge two lists
        while first and second:
            temp1, temp2 = first.next, second.next
            first.next, second.next = second, first.next
            first, second = temp1, temp2
        
