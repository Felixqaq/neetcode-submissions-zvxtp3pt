class TimeMap:

    def __init__(self):
        self.name = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.name[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        values = self.name[key]
        l = 0
        r = len(values)

        while l < r:
            mid = (l + r) // 2
            if values[mid][1] == timestamp:
                return values[mid][0]
            elif values[mid][1] > timestamp:
                r = mid
            else:
                l = mid + 1
        return values[r - 1][0] if r > 0 else ""
