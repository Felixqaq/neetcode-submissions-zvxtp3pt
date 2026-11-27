class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        count1 = {}
        for c in t:
            count1[c] = 1 + count1.get(c, 0)
        
        l = 0
        count2 = {}
        target = len(count1.keys())
        cur = 0
        res = [-1, -1]
        resLen = float('inf')
        for r in range(len(s)):
            c = s[r]
            count2[c] = 1 + count2.get(c, 0)
            if count1.get(c, 0) == count2.get(c, 0):
                cur += 1
                
                while target == cur:
                    if resLen > (r - l +1):
                        res = [l, r]
                        resLen = r-l+1
                    count2[s[l]] -= 1
                        
                    if count1.get(s[l], 0) > count2[s[l]]:
                        cur -= 1
                    l += 1
        l, r = res
        return s[l: r+1] if resLen != float('inf') else ""