import sys

from collections import deque


def solve() -> None:
    _data = sys.stdin.read().split()

    r,c  = map(int,_data[:2])

    matrix = [[int(ch) for ch in line] for line in _data[2:]]

    def bfs(start_i,start_j):

        queue = deque([(start_i,start_j)])

        while queue:

            row,col = queue.popleft()

            if row-1>=0 and matrix[row-1][col]==1:
                matrix[row-1][col]=0
                queue.append((row-1,col))

            if col-1>=0 and matrix[row][col-1]==1:
                matrix[row][col-1]=0
                queue.append((row,col-1))

            if row+1<r and matrix[row+1][col]==1:

                matrix[row+1][col]=0
                queue.append((row+1,col))

            if col+1<c and matrix[row][col+1]==1:
                matrix[row][col+1]=0
                queue.append((row,col+1))

    ans =0

    for i in range(r):
        for j in range(c):

            if matrix[i][j]==1:
                ans+=1
                bfs(i,j)

    print(ans)
            


if __name__ == "__main__":
    solve()
