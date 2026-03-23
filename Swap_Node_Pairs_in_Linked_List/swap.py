"""
Node class example:
+---------------------------+

class Node():
    def __init__(self, next = None):
        self.next = next

+---------------------------+
"""


class Node:
    def __init__(self, next=None):
        self.next = next


def swap_pairs(head):
    dummy = Node()
    dummy.next = head
    previous = dummy

    while previous.next and previous.next.next:
        a1 = previous.next
        a2 = previous.next.next

        a1.next = a2.next
        a2.next = a1
        previous.next = a2

        previous = a1
    return dummy.next
