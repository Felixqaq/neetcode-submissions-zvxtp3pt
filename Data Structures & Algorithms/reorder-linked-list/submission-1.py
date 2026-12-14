# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        linklist = []
        cur = head
        while cur:
            linklist.append(cur)
            cur = cur.next
        n = len(linklist)

        l = 0
        r = n - 1
        while l < r:
            linklist[l].next = linklist[r]
            linklist[r].next = linklist[l + 1]
            l += 1
            r -= 1
        
        linklist[l].next = None
        