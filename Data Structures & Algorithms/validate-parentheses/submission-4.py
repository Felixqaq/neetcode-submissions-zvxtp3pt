class Solution:
    def isValid(self, s: str) -> bool:
        correspond = {"]": "[", "}": "{", ")": "("}
        stack = []
        for c in s:
            if c not in correspond.keys():
                stack.append(c)
            else:
                if not stack or stack[-1] != correspond[c]:
                    return False
                stack.pop()
        return len(stack) == 0