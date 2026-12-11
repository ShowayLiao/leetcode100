import sys
from collections import Counter


def solve() -> None:

    data = sys.stdin.read().splitlines()

    if not data:
        return

    s = data[0]

    n = len(s)

    t = data[1]

    need = Counter(t)

    windows = {}

    valid = 0

    left = 0

    lenth = n+1

    start = 0

    for i,c in enumerate(s):

        if c in need:
            windows[c] = windows.get(c,0)+1

            if windows[c]==need[c]:
                valid+=1

        while valid==len(need):

            if i-left+1<lenth:

                lenth = i-left+1

                start = left

            left+=1

            if windows.get(s[left-1],0):

                if windows[s[left-1]] == need[s[left-1]]:
                    valid-=1

                windows[s[left-1]]-=1

    

    ch = s[start:start+lenth]


    if lenth<=n:
        print(ch)
    else:
        print()









if __name__ == "__main__":
    solve()