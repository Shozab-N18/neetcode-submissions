# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
    
#     def __str__(self):
#         return f"{self.val} -> {self.next}"

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # Find mid
        fast = slow = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        # Break up mid point
        second = slow.next
        slow.next = None

        # Reverse second half
        prev = None
        curr = second
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        # Merge together
        first = head
        second = prev

        while first and second:
            temp1 = first.next
            first.next = second

            temp2 = second.next
            second.next = temp1

            first, second = temp1, temp2
        
