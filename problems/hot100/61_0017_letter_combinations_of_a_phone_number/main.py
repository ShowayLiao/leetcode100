import sys

import json

def solve() -> None:
    _data = sys.stdin.read().split()

    if _data[0] in "-":

        print([])
        return

    vals = [int(ch) for ch in _data[0]]

    n = len(vals)

    path = []

    ans = []

    dia = {
        2:"abc",
        3:"def",
        4:"ghi",
        5:"jkl",
        6:"mno",
        7:"pqrs",
        8:"tuv",
        9:"wxyz"
    }

    def dfs(start:int):

        if start == n:
            ans.append("".join(path.copy()))
            return

        string = dia[vals[start]]

        for c in string:

            path.append(c)
            dfs(start+1)
            path.pop()

    dfs(0)

    print(json.dumps(ans,separators=(",",":")))




if __name__ == "__main__":
    solve()
