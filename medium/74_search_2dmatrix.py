"""
You are given an m x n integer matrix matrix with the following two properties:

Each row is sorted in non-decreasing order.
The first integer of each row is greater than the last integer of the previous row.
Given an integer target, return true if target is in matrix or false otherwise.

You must write a solution in O(log(m * n)) time complexity.



Example 1:


Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3
Output: true
Example 2:


Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 13
Output: false


Constraints:

m == matrix.length
n == matrix[i].length
1 <= m, n <= 100
-104 <= matrix[i][j], target <= 104
"""


class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        """2nd try: try linearization of the matrix and use binary search"""

        m = len(matrix)
        n = len(matrix[0])

        low = 0
        high = (m * n) - 1
        mid = (low + high) // 2

        while low <= high:
            row_idx = mid // n
            col_idx = mid % n

            if matrix[row_idx][col_idx] == target:
                return True

            if target < matrix[row_idx][col_idx]:
                high = mid - 1
            else:
                low = mid + 1

            mid = (low + high) // 2

        return False

    def searchMatrixUnoptimized(self, matrix: list[list[int]], target: int) -> bool:
        """Find in which row do we have the target, then proceed to a binary search on the corresponding row -> O(m * logn) complexity"""

        idx = 0

        while idx < len(matrix) and target > matrix[idx][0]:
            if matrix[idx][0] == target:
                return True

            idx += 1

        idx -= 1

        # Proceed binary search on the row
        row = matrix[idx]

        low = 0
        high = len(row) - 1
        mid = (high + low) // 2

        while low <= high:
            if row[mid] == target:
                return True
            elif target < row[mid]:
                high = mid - 1
            else:
                low = mid + 1

            mid = (high + low) // 2

        return False


if __name__ == "__main__":
    solver = Solution()

    matrix = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    target = 3

    print(solver.searchMatrix(matrix, target))
