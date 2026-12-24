class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __str__(self):
        values = []
        curr = self

        while curr:
            values.append(str(curr.val))
            curr = curr.next

        return " -> ".join(values) + " -> None"
        
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # split in half
        slow = head
        fast = head.next
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
            
        list2 = slow.next
        slow.next = None
        
        # reverse second half
        prev = None
        curr = list2
        while curr:
            temp = curr.next
            curr.next = prev
            curr, prev = temp, curr

        list2 = prev
        list1 = head

        dummy = ListNode()
        res = dummy
        # merge
        while list1 and list2:
            res.next = list1
            list1 = list1.next
            res = res.next

            res.next = list2
            list2 = list2.next
            res = res.next
        
        if list1: res.next = list1
        if list2: res.next = list2