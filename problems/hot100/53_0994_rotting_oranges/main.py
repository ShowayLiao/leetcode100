import sys

from collections import deque


def solve() -> None:
    _data = sys.stdin.buffer.read().splitlines()

    r,c = map(int,_data[0].split())

    matrix = [list(map(int,line.split())) for line in _data[1:]]

    queue = deque([])

    fresh = 0

    direct = [(-1,0),(0,-1),(1,0),(0,1)]

    ans = 0

    for i in range(r):
        for j in range(c):
            if matrix[i][j]==2:
                queue.append((i,j))

            elif matrix[i][j]==1:
                fresh+=1


    while queue and fresh>0:

        ls = len(queue)

        ans+=1

        for _ in range(ls):

            row,col = queue.popleft()
                
            for (i,j) in direct:

                if 0<=row+i<r and 0<=col+j<c and matrix[row+i][col+j]==1:
                    fresh-=1
                    matrix[row+i][col+j]=2
                    queue.append((row+i,col+j))

        



    if fresh==0:
        print(ans)

    else:
        print(-1)





    
        




if __name__ == "__main__":
    solve()
