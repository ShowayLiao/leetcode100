import sys


def solve() -> None:
    _data = sys.stdin.read().split()

    r,c = map(int,_data[:2])

    matrix = [[ch for ch in word] for word in _data[2:2+r]]

    s = _data[-1]

    n = len(s)

    path = set()

    direct = [(-1,0),(0,-1),(1,0),(0,1)]

    def dfs(row,col,index):

        if index == n:

            return True

        if not 0<=row<r or not 0<=col<c or matrix[row][col]!=s[index] or (row,col) in path:
            return False

        path.add((row,col))

        founded = any(dfs(row+i,col+j,index+1) for (i,j) in direct)

        path.remove((row,col))

        return founded


    ans = any(dfs(ii,jj,0) for ii in range(r) for jj in range(c))

    if ans:
        print("true")

    else:
        print("false")



                






if __name__ == "__main__":
    solve()
