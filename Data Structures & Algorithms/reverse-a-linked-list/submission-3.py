class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # base case
        if not head or not head.next:
            return head
        
        newHead = self.reverseList(head.next)

        # reverse the link
        head.next.next = head
        head.next = None

        return newHead