import sys

import json


def solve() -> None:
    _data = sys.stdin.read().split()

    s = _data[0]

    s_n = len(s)

    array = []

    ans = []

    def dfs(start:int):

        if start==s_n:

            ans.append(array.copy())
            return

        for i in range(start+1,s_n+1):

            part = s[start:i]

            if part == part[::-1]:

                array.append(part)

                dfs(i)

                array.pop()


    dfs(0)

    print(json.dumps(ans,separators=(",",":")))







if __name__ == "__main__":
    solve()
