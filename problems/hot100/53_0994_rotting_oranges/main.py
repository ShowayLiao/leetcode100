import sys

from collections import deque


def solve() -> None:
    _data = sys.stdin.buffer.read().splitlines()

    r,c = map(int,_data[0].split())

    matrix = [list(map(int,line.split())) for line in _data[1:]]

    queue = deque([])

    fresh = 0

    for i in range(r):

        for j in range(c):

            if matrix[i][j]==2:

                queue.append((i,j))

            if matrix[i][j]==1:

                fresh+=1


    minute = 0

    def uneat(u_r,u_c):

        nonlocal fresh,matrix,queue

        fresh-=1
        matrix[u_r][u_c] = 2
        queue.append((u_r,u_c))



    while queue and fresh>0:

        ls = len(queue)

        for _ in range(ls):

            row,col = queue.popleft()

            if row-1>=0 and matrix[row-1][col]==1:
                uneat(row-1,col)

            if col-1>=0 and matrix[row][col-1]==1:

                uneat(row,col-1)

            if row+1<r and matrix[row+1][col]==1:

                uneat(row+1,col)

            if col+1<c and matrix[row][col+1]==1:

                uneat(row,col+1)

        minute+=1


    if fresh==0:
        print(minute)

    else:
        print(-1)

        

        
    
        




if __name__ == "__main__":
    solve()
