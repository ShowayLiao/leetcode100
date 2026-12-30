import sys
import json

def solve() -> None:
    _data = sys.stdin.read().split()

    k,t = map(int,_data[:2])

    vals = list(map(int,_data[2:]))

    path = []

    ans = []

    def dfs(start:int):

        if sum(path)==t:

            ans.append(path.copy())

            return

        elif sum(path)>t:
            return

        for i in range(start,k):

            path.append(vals[i])

            dfs(i)

            path.pop()

    dfs(0)

    print(json.dumps(ans,separators=(",",":")))


if __name__ == "__main__":
    solve()
