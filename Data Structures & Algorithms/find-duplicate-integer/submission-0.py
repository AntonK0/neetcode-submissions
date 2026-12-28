class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        """
        1 to n
        
        edge case
        - repeated number is repeated more than 1 time
        - only 2 numbers
        """
        # recognizes that this is linked list
        # val of num[i] is the index to the next num
        # run floyd's algo to find the start of the cycle

        if len(nums) == 2:
            return 1
        
        slow_ptr = 0
        fast_ptr = 0
        cycle_ptr = 0

        while True:
            slow_ptr = nums[slow_ptr]
            fast_ptr = nums[nums[fast_ptr]]
            if slow_ptr == fast_ptr:
                break

        while True:
            slow_ptr = nums[slow_ptr]
            cycle_ptr = nums[cycle_ptr]
            if cycle_ptr == slow_ptr:
                break

        return cycle_ptr

