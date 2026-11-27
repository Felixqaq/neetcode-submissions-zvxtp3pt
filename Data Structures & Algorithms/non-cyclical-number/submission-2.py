class Solution:
    def isHappy(self, n: int) -> bool:
        cal = set()
        while n != 1:
            total = 0
            while n != 0:
                r = n % 10
                total += r ** 2
                n = n // 10
            if total in cal:
                return False
            cal.add(total)
            n = total
        return True 