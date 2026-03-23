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


def loop_size(node):
    slow = node
    fast = node
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            slow = node
            while fast != slow:
                slow = slow.next
                fast = fast.next
            k = 0
            slow_ = slow
            slow_ = slow_.next
            while slow_ != slow:
                slow_ = slow_.next
                k += 1
            return k + 1
