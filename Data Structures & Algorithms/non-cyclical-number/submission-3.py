class Solution:
    def isHappy(self, n: int) -> bool:
        slow, fast = n, self.cal(n)

        while slow != fast:
            fast = self.cal(fast)
            fast = self.cal(fast)
            slow = self.cal(slow)

        return True if fast == 1 else False
 
    def cal(self, n: int) -> int:
        digit = 0
        
        while n:
            digit += (n % 10) ** 2
            n //= 10
            
        return digit