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
    def __init__(self, source, dest):
        self.source = source
        self.dest = dest

    def __str__(self) -> str:
        return str(self.source) + "\n" + str(self.dest)


def move_node(source: Node, dest: Node):
    # Your code goes here.
    # Remember to return the context.
    if source is None:
        raise TypeError("error should be thrown when source list is empty")
    s = Node(source.data, source.next)
    s.next = dest
    dest = s
    return Context(source.next, dest)


# print(move_node(Node(1, Node(2, Node(3, None))), Node(1, Node(2, Node(3, None)))))
