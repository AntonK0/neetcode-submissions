class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """
        find the target index
        3, 4, 5, 6, 1, 2 -> 6, 1, 2, 3, 4, 5 ->

        check which side of mid is the rotation
        """
        l_ptr = 0
        r_ptr = len(nums) - 1
        m = None

        while l_ptr <= r_ptr:
            m = (l_ptr + r_ptr) // 2
            if nums[m] == target:
                return m
            else:
                if nums[m] > nums[r_ptr]: # rotation on right
                    if nums[l_ptr] <= target < nums[m]:
                        r_ptr = m - 1
                    else:
                        l_ptr = m + 1
                else:
                    if nums[m] < target <= nums[r_ptr]:
                        l_ptr = m + 1
                    else:
                        r_ptr = m - 1

        return -1
