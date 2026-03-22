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


def remove_duplicates(head):
    if not head:
        return None
    node = head
    while True:
        if node.next is None:
            break
        k = node.next
        while k.data == node.data:
            if k.next is None:
                node.next = None
                return head
            k = k.next
        node.next = k
        node = node.next
    return head


# print(remove_duplicates(Node(1, Node(1, Node(2, Node(3))))))
# print(remove_duplicates(Node(1, Node(2, Node(2)))))
