import sys

from collections import deque

class TreeNode:

    def __init__(self,val):
        self.val = val
        self.left = None
        self.right = None


def build_node(data:list):

    if not data:
        return

    root = TreeNode(int(data[0]))

    queue = deque([root])

    index = 1

    while queue and index<len(data):

        node = queue.popleft()

        if data[index]!="null":

            node.left = TreeNode(int(data[index]))

            queue.append(node.left)

        index+=1

        if index<len(data) and data[index]!="null":

            node.right = TreeNode(int(data[index]))

            queue.append(node.right)

        index+=1


    return root

def solve():

    data = sys.stdin.read().split()

    if not data:

        return

    root = build_node(data[1:])

    queue = deque([root])

    ans = []

    while queue:

        ls = len(queue)

        for i in range(ls):

            node = queue.popleft()

            if i == ls-1:

                ans.append(node.val)

            if node.left:

                queue.append(node.left) 


            if node.right:

                queue.append(node.right)

    print(*ans)




if __name__ == "__main__":


    solve()

