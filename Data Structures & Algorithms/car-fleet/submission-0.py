class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        """
        n cars
        input:
        - position array
        - speed array
        - target destination

        output
        - number of fleets
        """

        # create an array where both the position and speed array are combines
        n = len(position)
        array_both = [(position[i], speed[i]) for i in range(n)]

        # sort the array with position in reverse order
        array_both.sort(reverse=True)

        time_stack = [] # time = (final pos - curr pos) / speed

        for i in range(n):
            pos, spd = array_both[i]
            time = (target - pos) / spd
            if time < 0:
                continue
            if len(time_stack) == 0:
                time_stack.append(time)
            elif time <= time_stack[-1]:
                continue
            else:
                time_stack.append(time)

        return len(time_stack)

