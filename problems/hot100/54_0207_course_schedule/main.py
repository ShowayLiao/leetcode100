import sys

from collections import deque


def solve() -> None:
    _data = sys.stdin.read().split()


    n,m = map(int,_data[:2])

    graph = [[] for _ in range(n)]

    indegree = [0]*n

    for i in range(2,2*m+2,2):

        graph[int(_data[i+1])].append(int(_data[i]))

        indegree[int(_data[i])]+=1

    queue = deque([i for i in range(n) if indegree[i]==0])

    unlearned = n

    while queue:

        course = queue.popleft()

        unlearned-=1

        for pre in graph[course]:

            indegree[pre]-=1

            if indegree[pre]==0:

                queue.append(pre)

        

    if unlearned==0:
        print("true")

    else:
        print("false")





if __name__ == "__main__":
    solve()
