import sys
import json

def solve() -> None:
    _data = sys.stdin.buffer.read().split()

    n = int(_data[0])

    cols = set()

    path = []

    top_left = set()

    top_right = set()

    boards = []


    def dfs(row:int):

        if row==n:

            boards.append(
                ["."*col+"Q"+"."*(n-col-1)
                for col in path]
            )

            return

        for col in range(n):

            diff = col-row
            total = col+row

            if diff in top_left or total in top_right or col in cols:
                continue

            path.append(col)

            top_left.add(diff)
            top_right.add(total)
            cols.add(col)

            dfs(row+1)

            path.pop()
            top_left.remove(diff)
            top_right.remove(total)
            cols.remove(col)


    dfs(0)

    print(json.dumps(boards,separators=(",",":")))





        




if __name__ == "__main__":
    solve()
