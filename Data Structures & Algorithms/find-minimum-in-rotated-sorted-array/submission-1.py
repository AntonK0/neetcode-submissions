class Solution:
    def findMin(self, nums: List[int]) -> int:
        """
        3, 4, 5, 6, 1, 2

        min value is when both the left and the right are smaller

        """

        n = len(nums)

        left = 0
        right = n - 1
        middle = None

        if n == 1:
            return nums[0]

        while left <= right:
            # get middle
            middle = (left + right) // 2
            # check if middle is the smallest between its neighbors, if it is, return value
            if nums[middle] < nums[(middle + 1 + n) % n] and nums[middle] < nums[(middle - 1 + n) % n]:
                return nums[middle]
            # if middle > right end value, min is on right side -> move left to middle
            elif nums[middle] > nums[right]:
                left = middle + 1
            # else, move right to middle
            else:
                right = middle - 1