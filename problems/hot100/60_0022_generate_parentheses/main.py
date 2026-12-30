import sys

import json

def solve() -> None:
    _data = sys.stdin.buffer.read().split()

    n = int(_data[0])

    path = []

    ans = []

    def dfs(left:int,right:int):

        if left==n and right==n:
            ans.append("".join(path.copy()))
            return

        if left>n:
            return


        if right<left:

            path.append(")")

            dfs(left,right+1)

            path.pop()

        
        if left<n:

            path.append("(")

            dfs(left+1,right)

            path.pop()




    dfs(0,0)

    print(json.dumps(ans,separators=(",",":")))


if __name__ == "__main__":
    solve()
