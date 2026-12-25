class TimeMap:

    def __init__(self):
        # let the data structure be a hash table where the name is the key and the value is the (time, mood)
        # table = dict, value = list
        from collections import defaultdict
        self.table = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.table[key].append((timestamp, value))
        self.table[key].sort()

    def get(self, key: str, timestamp: int) -> str:
        value_list = self.table.get(key)
        if value_list is None:
            return ""
        if value_list[0][0] > timestamp:
            return ""
        l_index = 0
        r_index = len(value_list) - 1

        while l_index <= r_index:
            m = (l_index + r_index) // 2
            if value_list[m][0] == timestamp:
                return value_list[m][1]
            elif value_list[m][0] > timestamp:
                r_index = m - 1
            else:
                l_index = m + 1

        if value_list[m][0] > timestamp:
            m -= 1

        return value_list[m][1]
