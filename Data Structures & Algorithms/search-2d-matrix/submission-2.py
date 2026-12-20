class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix) # m = 3
        n = len(matrix[0]) # n = 4
        lef, rig = 0, (m*n)-1
        while lef <= rig:
            mid = (lef + rig) // 2
            row = mid // n
            col = mid % n
            mid_num = matrix[row][col]
            if mid_num == target:
                return True
            elif mid_num < target:
                lef = mid + 1
            else:
                rig = mid - 1
        return False


