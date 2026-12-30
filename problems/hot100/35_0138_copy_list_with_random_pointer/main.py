import sys

class Node:
    def __init__(self,val,next= None,random = None):
        self.v = val
        self.next = next
        self.random = random


def build_list(data:list,n:int):

    dummy = Node(0)

    cur = dummy

    random = []

    node_list = []

    for i in range(0,2*n,2):

        cur.next = Node(data[i])
        cur = cur.next
        node_list.append(cur)
        random.append(data[i+1])

    for i,node in enumerate(node_list):

        if random[i]!=-1:
            node.random = node_list[random[i]]


    return dummy.next


def solve():

    _data = sys.stdin.read().split()

    n = int(_data[0])

    vals = list(map(int,_data[1:]))

    head = build_list(vals,n)

    copy_list = []

    node_dict = {}

    dummy = Node(0)

    cur = dummy

    for i in range(n):

        cur.next = Node(head.v,random=head.random)
        node_dict[head] = i
        cur = cur.next
        head = head.next
        copy_list.append(cur)

        


    cur = dummy.next

    index_list = []

    for i in range(n):

        index = node_dict.get(cur.random,-1)

        index_list.append(index)

        if index!=-1:
            cur.random = copy_list[index]

        cur = cur.next

    cur = dummy.next

    print(len(copy_list))

    for i in range(n):

        print(cur.v,index_list[i])

        cur = cur.next


    

    






    
        


    


if __name__ == "__main__":
    solve()
