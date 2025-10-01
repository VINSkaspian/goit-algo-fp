
from .linked_list import SinglyLinkedList, Node
from .algorithms import reverse, insertion_sort, merge_sorted

def main():
    ll = SinglyLinkedList()
    for v in [5, 1, 4, 2, 3]:
        ll.push_front(v)
    print("original:", ll.to_list())

    ll.head = reverse(ll.head)
    print("reversed:", ll.to_list())

    ll.head = insertion_sort(ll.head)
    print("sorted:", ll.to_list())

    # merge demo: merge with [0,2,6]
    n0 = Node(0, Node(2, Node(6)))
    merged = merge_sorted(ll.head, n0)
    cur, out = merged, []
    while cur:
        out.append(cur.value); cur = cur.next
    print("merged:", out)

if __name__ == "__main__":
    main()
