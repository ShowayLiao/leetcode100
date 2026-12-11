import sys
from typing import Optional

class Node:

    def __init__(self,val:int):
        self.val = val
        self.next = None

    def __iter__(self):
        cur = self

        while cur is not None:
            yield cur
            cur = cur.next


def build_node(data:list)->Node:

    if not data:
        return

    dummy = Node(0)

    cur =dummy

    for _,d in enumerate(data):
        cur.next = Node(int(d))
        cur = cur.next


    return dummy.next


def split(head:Node):

    slow = head

    fast = head

    while fast is not None and fast.next is not None:

        pre = slow
        slow = slow.next
        fast = fast.next.next

    pre.next = None

    return head,slow


def sort_two(a:Node,b:Node):

    dummy = Node(0)

    cur = dummy

    while a and b:
        if a.val<b.val:
            cur.next = a
            a = a.next

        else:
            cur.next = b
            b = b.next

        cur = cur.next


    cur.next = a if a else b

    return dummy.next




def sort(head:Node)->Node:

    if head is None:
        return

    if head.next is None:
        return head

    left,right = split(head)

    a = sort(left)

    b = sort(right)

    return sort_two(a,b)





    


def solve():

    data = sys.stdin.buffer.read().split()

    if not data:
        return

    n = int(data[0])

    if n ==0:
        print("empty")
        return

    head = build_node(data[1:])

    head = sort(head)

    ans = []

    for node in head:
        ans.append(node.val)

    print(*ans)





if __name__ == "__main__":
    solve()
