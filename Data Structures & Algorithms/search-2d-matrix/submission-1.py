class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        r = len(matrix)*len(matrix[0])

        while l < r:
            mid = int((l + r) / 2)
            col = mid // len(matrix[0])
            row = mid % len(matrix[0])
            if matrix[col][row] == target:
                return True
            elif matrix[col][row] < target:
                l = mid + 1
            else:
                r = mid
        return False