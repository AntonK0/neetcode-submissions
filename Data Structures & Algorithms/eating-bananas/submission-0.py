class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        """
        h = number of hours you have to eat
        k = rate of eating bananas
        k = number of bananas / hour

        we know that the maximum eating speed is the max number of bananas in a tile
        Therefore, we can binary search for the minimum eating speed that satisfies the constraint
        """
        from math import ceil
        max_rate = max(piles) # O(n)
        # k = 1 to max_rate

        def can_finish(rate, time_limit) -> bool:
            current_hour = 0
            for pile in piles:
                hour_for_pile = ceil(pile / rate)
                current_hour += hour_for_pile
                if current_hour > time_limit:
                    return False
            return True

        left_rate = 1
        right_rate = max_rate

        while left_rate <= right_rate:
            # get middle
            k = (left_rate + right_rate) // 2
            # if can finish, move right_rate to middle - 1
            if can_finish(k, h):
                right_rate = k - 1
            # else, move left_rate to middle + 1
            else:
                left_rate = k + 1
        # check if middle can finish, if not, +1
        if can_finish(k, h) == False:
            k += 1
        # return rate
        return k
