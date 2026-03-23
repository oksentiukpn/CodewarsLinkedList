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


class Context(object):
    def __init__(self, first, second):
        self.first = first
        self.second = second


def alternating_split(head):
    # Your code goes here.
    # Remember to return the context.
    first = Node(head.data)
    f = first
    head = head.next
    second = Node(head.data)
    s = second
    head = head.next
    while head:
        first.next = Node(head.data)
        first = first.next
        head = head.next
        if not head:
            break
        second.next = Node(head.data)
        second = second.next
        head = head.next
    return Context(f, s)


# l = Node(1, Node(2, Node(3, Node(4, Node(5)))))
# print(alternating_split(l).first)  # 1 -> 3 -> 5 -> None
# print(alternating_split(l).second)  # 2 -> 4 -> None
