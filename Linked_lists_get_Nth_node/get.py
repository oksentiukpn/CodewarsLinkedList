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


def get_nth(node: Node, index: int) -> Node:
    n = node
    if node is None:
        raise TypeError("None linked list should throw error.")
    if index < 0:
        raise TypeError("Invalid index value should throw error.")
    for i in range(index):
        try:
            n = n.next
            if n is None:
                raise TypeError("Invalid index value should throw error.")
        except AttributeError:
            raise TypeError("Invalid index value should throw error.")
    return n


# print(get_nth(Node(1, Node(2, Node(3, None))), 3))
