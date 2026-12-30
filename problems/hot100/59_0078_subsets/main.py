import sys

import json


def solve() -> None:
    _data = sys.stdin.buffer.read().split()

    n = int(_data[0])

    vals = list(map(int,_data[1:]))

    vals.sort()

    path = []

    ans = []

    def dfs(start:int):

        ans.append(path.copy())

        for i in range(start,n):

            path.append(vals[i])

            dfs(i+1)

            path.pop()

    dfs(0)


    print(json.dumps(ans,separators=(",",":")))




if __name__ == "__main__":
    solve()
