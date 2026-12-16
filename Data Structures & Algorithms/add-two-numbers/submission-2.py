# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        sum1 = l1.val
        sum2 = l2.val
        count = 1
        while l1.next:
            l1 = l1.next
            sum1 += l1.val * (10 ** count)
            count += 1
        
        count = 1
        while l2.next:
            l2 = l2.next
            sum2 += l2.val * (10 ** count)
            count += 1
        # print(sum1)
        # print(sum2)
        total = sum1 + sum2
        head = ListNode(0)
        if total == 0:
            return head
        cur = head
        while total:
            cur.next = ListNode(total % 10)
            total //= 10
            cur = cur.next
        return head.next