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


def push(head: Node | None, data):
    # Your code goes here.
    return Node(data, head)


def build_one_two_three():
    # Your code goes here.
    return Node(1, Node(2, Node(3, None)))
