import sys

from collections import deque


def solve() -> None:
    _data = sys.stdin.read().split()

    r,c  = map(int,_data[:2])

    matrix = [[int(ch) for ch in line] for line in _data[2:]]

    ans = 0

    direct = [(-1,0),(0,-1),(1,0),(0,1)]

    def dfs(row_start,col_start):

        stack = [(row_start,col_start)]

        while stack:

            row,col = stack.pop()

            if not 0<=row<r or not 0<=col<c or matrix[row][col]==0:
                continue

            matrix[row][col] = 0

            for (i,j) in direct:
                stack.append((row+i,col+j))

    for ii in range(r):

        for jj in range(c):

            if matrix[ii][jj]==1:
                ans+=1

                dfs(ii,jj)
        


    print(ans)
            


if __name__ == "__main__":
    solve()
