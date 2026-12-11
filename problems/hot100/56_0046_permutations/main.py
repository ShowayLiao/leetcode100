import sys

import json

def solve() -> None:
    _data = sys.stdin.buffer.read().split()
    n = int(_data[0])

    vals = list(map(int,_data[1:]))

    vals.sort()

    path = set()

    array = []

    ans = []

    def dfs():

        if len(path)==n:

            ans.append(array.copy())

            return

        for i in range(n):

            if i in path:

                continue

            array.append(vals[i])
            path.add(i)

            dfs()

            array.pop()
            path.remove(i)


    dfs()
    print(json.dumps(ans,separators=(",",":")))





if __name__ == "__main__":
    solve()
