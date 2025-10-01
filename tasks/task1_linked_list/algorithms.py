
from .linked_list import Node

def reverse(head: Node) -> Node:
    prev, cur = None, head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev, cur = cur, nxt
    return prev

def insertion_sort(head: Node) -> Node:
    dummy = Node(0)
    cur = head
    while cur:
        prev = dummy
        while prev.next and prev.next.value < cur.value:
            prev = prev.next
        nxt = cur.next
        cur.next = prev.next
        prev.next = cur
        cur = nxt
    return dummy.next

def merge_sorted(a: Node, b: Node) -> Node:
    dummy = Node(0); tail = dummy
    while a and b:
        if a.value <= b.value:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b
    return dummy.next
