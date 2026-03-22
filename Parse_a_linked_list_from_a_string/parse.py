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


def linked_list_from_string(list_repr: str) -> Node | None:
    return (
        None
        if not (lst := list_repr.split(" -> ")) or lst[0] == "None"
        else Node(int(lst[0]), next=linked_list_from_string(" -> ".join(lst[1:])))
    )


# def stringify(node: "Node") -> str:
#     return f"{node.data} -> {stringify(node.next)}" if node else "None"


# print(linked_list_from_string("0 -> 1 -> 3 -> -1 -> None"))
