class Node:
    def __init__(self, value, key, next = None, prev = None):
        self.val = value
        self.key = key
        self.next = next
        self.prev = next

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.head = None
        self.tail = None
        self.cache = {} # {key : node}

    def get(self, key: int) -> int:
        node = self.cache.get(key)
        if node is None:
            return -1
        # move node to back of cache
        self.remove(node)
        self.add_node_to_end(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        # already exists
        if self.cache.get(key) is not None:
            node = self.cache.get(key)
            self.remove(node)
            self.add_node_to_end(node)
            node.val = value
        # does not exist
        # less than capacity
        elif self.size < self.capacity:
            node = Node(value, key)
            self.add_node_to_end(node)
            self.cache[key] = node
        # at capacity
        else:
            node = Node(value, key)
            # remove head
            removed_node = self.head
            self.remove(removed_node)
            del self.cache[removed_node.key]

            self.add_node_to_end(node)
            self.cache[key] = node
        

    # cache dictionary update handled by put and get
    def remove(self, node):
        # if only 1 element
        if node.next is None and node.prev is None:
            self.head = None
            self.tail = None
        # if head
        elif node == self.head:
            self.head = node.next
            self.head.prev = None
        # if tail
        elif node == self.tail:
            self.tail = node.prev
            self.tail.next = None
        # if middle
        else:
            prev_node = node.prev
            next_node = node.next
            prev_node.next = next_node
            next_node.prev = prev_node
            node.prev, node.next = None, None
        self.size -= 1

    def add_node_to_end(self, node):
        # no node
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            node.prev = self.tail
            self.tail = node
        self.size += 1
