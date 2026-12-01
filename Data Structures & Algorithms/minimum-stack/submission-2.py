class MinStack:

    def __init__(self):
        self.stack = []
        self.heap = []
        self.i = 0

    def push(self, val: int) -> None:
        self.stack.append([val, self.i])
        heapq.heappush(self.heap, (val, self.i))
        self.i += 1

    def pop(self) -> None:
        self.stack.pop()
        if self.stack == []:
            self.heap = []

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        while self.stack[-1][1] < self.heap[0][1]:
            heapq.heappop(self.heap)
        return self.heap[0][0]
    