class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l, r = 0, len(matrix) - 1

        while l <= r:
            mid = (l + r) // 2
            if matrix[mid][0] == target:
                return True 
            elif matrix[mid][0] < target:
                l = mid + 1
            else: 
                r = mid - 1

        row = r

        x, y = 0, len(matrix[0]) - 1

        if r < 0:
            return False

        while x <= y:
            mid = (x + y) // 2
            if matrix[row][mid] == target:
                return True 
            elif matrix[row][mid] < target:
                x = mid + 1
            else: 
                y = mid - 1

        return False