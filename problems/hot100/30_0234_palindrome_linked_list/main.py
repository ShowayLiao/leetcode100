import sys

class Node:
    def __init__(self,val:int):
        self.val = val
        self.next = None
        self.pre = None


def build_node(data:list)->tuple[Node,Node]:

    if not data:
        return

    dummy = Node(0)

    cur = dummy

    for v in data:
        cur.next = Node(int(v))

        pre = cur

        cur = cur.next

        cur.pre = pre

    head = dummy.next

    head.pre = None


    return head,cur



def solve():

    data = sys.stdin.buffer.read().split()

    if not data:
        return

    n = int(data[0])

    if n==0 or n==1:
        print("true")
        return

    head,tail = build_node(data[1:])

    while head.pre is not tail and head is not tail:
        if head.val != tail.val:
            print("false")
            return

        head = head.next
        tail = tail.pre

    print("true")

    

    
    


if __name__ == "__main__":

    solve()
