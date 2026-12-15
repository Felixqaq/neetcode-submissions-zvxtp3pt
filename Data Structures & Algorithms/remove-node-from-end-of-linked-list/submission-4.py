# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        prev = None
        cur = head
        for _ in range(n):
            cur = cur.next
        fast = cur
        slow = head

        while fast:
            fast = fast.next
            prev = slow
            slow = slow.next

        
        if slow == head:
            return head.next
        if prev == None:
            return None
        prev.next = slow.next
        return head