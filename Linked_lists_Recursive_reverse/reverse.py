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


def reverse(head: Node) -> Node:
    if head is None:
        return None
    start = head
    if head.next is None:
        return head
    while True:
        head = head.next
        if head.next is None:
            break
    k = start
    while k.next.next is not None:
        k = k.next
    k.next = None
    return Node(head.data, reverse(start) if start else None)


# print(reverse(Node(1, Node(2, Node(3)))))
