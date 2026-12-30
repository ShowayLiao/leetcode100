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

    done = []

    while queue:

        course = queue.popleft()

        done.append(course)

        for c in graph[course]:

            indegree[c]-=1

            if indegree[c]==0:

                queue.append(c)

    if len(done)==n:
        print("true")

    else:
        print("false")


if __name__ == "__main__":
    solve()
