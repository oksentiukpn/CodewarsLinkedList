"""
Node class example:
+---------------------------+

class Node():
    def __init__(self, data, next = None):
        self.data = data
        self.next = next

+---------------------------+
"""


class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

    def __str__(self):
        return f"{self.data} -> {str(self.next)}" if self else "None"


def sorted_insert(head: Node, data):
    if not head:
        return Node(data)
    node = Node(float("-inf"), head)
    start = node
    try:
        while node.next.data < data:
            node = node.next
    except AttributeError:
        pass
    node.next = Node(data, node.next)
    return start.next


# sortedInsert(3 -> 5 -> 9 -> null, 7) === 3 -> 5 -> 7 -> 9 -> null)
# print(sorted_insert(Node(3, Node(5, Node(9))), 7))
# print(sorted_insert(Node(1, Node(2, Node(3))), 4))
# print(sorted_insert(Node(1, Node(2, Node(3))), 0))
# print(sorted_insert(Node(1, Node(2, Node(3))), 2))
# print(sorted_insert(Node(1, None), 0))
# print(sorted_insert(None, 0))
