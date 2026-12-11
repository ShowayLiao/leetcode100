import sys
import heapq

class Node:

    def __init__(self,val):
        self.val = val
        self.next = None


    def __iter__(self):
        cur = self

        while cur is not None:

            yield cur

            cur = cur.next




def build_node(data:list):

    dummy = Node(0)

    cur = dummy

    for d in data:

        cur.next = Node(int(d))

        cur = cur.next

    return dummy.next


def solve(h = None):

    data = sys.stdin.read().split()

    if not data:

        return

    k = int(data[0])

    pos = 1

    heads = []

    heap = []

    for i in range(k):

        n = int(data[pos])

        pos+=1

        head = build_node(data[pos:pos+n])

        if head:

            heads.append(head)

            heap.append((head.val,i,head))

        pos+=n

    dummy = Node(0)

    cur = dummy
    
    if h:

        heapq.heapify(heap)

        

        while heap:

            v,i,node = heapq.heappop(heap)

            cur.next = node

            if node.next:

                heapq.heappush(heap,(node.next.val,i,node.next))

            cur = cur.next

    else:

        pass

    ans = []

    if dummy.next is None:

        print("empty")

        return
        


    for node in dummy.next:

        ans.append(node.val)
    
        
    print(*ans)
    




if __name__ == "__main__":
    solve(1)