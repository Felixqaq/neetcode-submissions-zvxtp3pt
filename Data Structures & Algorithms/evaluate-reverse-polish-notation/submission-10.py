class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        comma = set(["+", "-", "*", "/"])
        for t in tokens:
            if t == "+":
                x = stack.pop()
                y = stack.pop()
                stack.append(x + y)

            if t == "-":
                x = stack.pop()
                y = stack.pop()
                stack.append(y - x)

            if t == "/":
                x = stack.pop()
                y = stack.pop()
                
                stack.append(int(y/x))

            if t == "*":
                x = stack.pop()
                y = stack.pop()
                stack.append(x * y)
            
            if t not in comma:
                stack.append(int(t))
        
        return stack[0]