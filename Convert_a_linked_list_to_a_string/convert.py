"""
Node class example:
+---------------------------+

class Node():
    def __init__(self, data, next = None):
        self.data = data
        self.next = next

+---------------------------+
"""


def stringify(node: "Node") -> str:
    return f"{node.data} -> {stringify(node.next)}" if node else "None"
