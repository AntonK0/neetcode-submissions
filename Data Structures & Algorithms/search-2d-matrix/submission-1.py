class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        """
        use binary search
        - first check row
        - second check col
        
        m = # of rows
        n = # of cols

        edge cases:
        - can there be empty matrix? no
        - can numbers be negative or zero? yes
        """
        m = len(matrix)
        n = len(matrix[0])

        # i = the index of the row
        # j = the index of the col

        # find the row of the target
        i_left = 0
        i_right = m - 1
        middle_row = None

        while i_left <= i_right:
            middle_row = (i_right + i_left) // 2
            if matrix[middle_row][0] == target:
                return True
            elif matrix[middle_row][0] < target:
                i_left = middle_row + 1
            else:
                i_right = middle_row - 1

        # check if target is smaller than the first element of the middle row, if not, middle row is the previous row
        if matrix[middle_row][0] > target:
            middle_row -= 1

        # now find the target in the row
        j_left = 0
        j_right = n - 1
        middle_col = None

        while j_left <= j_right:
            middle_col = (j_left + j_right) // 2
            if matrix[middle_row][middle_col] == target:
                return True
            elif matrix[middle_row][middle_col] < target:
                j_left = middle_col + 1
            else:
                j_right = middle_col - 1
        
        # not found
        return False