import sys

class Node:

    def __init__(self,val):
        self.val = val  
        self.next = None


def build_node(data:list,suffix:Node = None):

    dummy = Node(0)

    cur = dummy

    for d in data:

        cur.next = Node(int(d))

        cur = cur.next

    cur.next = suffix

    return dummy.next



def solve():

    data = sys.stdin.buffer.read().split()

    if not data:
        return

    na = int(data[0])

    va = list(map(int,data[1:1+na]))

    nb = int(data[1+na])

    vb = list(map(int,data[2+na:2+na+nb]))

    ns = int(data[2+na+nb])

    vs = list(map(int,data[3+na+nb:]))    

    head_share = build_node(vs)

    head_a = build_node(va,head_share)

    head_b = build_node(vb,head_share)

    p = head_a

    q = head_b

    while p is not q:

        p = p.next if p else head_b

        q = q.next if q else head_a

    if p is None or q is None:
        print(-1)
        return

    cur = head_a

    i = 0

    while cur is not p:
        cur = cur.next

        i+=1

    print(i)






if __name__ == "__main__":
    solve()
