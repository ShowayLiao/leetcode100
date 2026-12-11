import sys


def solve() -> None:
    _data = sys.stdin.read().split()

    r,c = map(int,_data[:2])

    matrix = [[ch for ch in word] for word in _data[2:2+r]]

    s = _data[-1]

    s_n = len(s)

    direct = [(-1,0),(0,-1),(1,0),(0,1)]

    path = set()

    def dfs(row:int,col:int,index:int):

        if index==s_n:
            return True
        
        if (not 0<=row<r or 
            not 0<=col<c or 
            (row,col) in path or 
            matrix[row][col]!=s[index]):
            return False


        path.add((row,col))

        founded = any(
            dfs(row+rd,col+cd,index+1) for (rd,cd) in direct
        )

        

        if founded:
            return True
        else:
            path.remove((row,col))
            return False


    

    print("true") if any(dfs(i,j,0) for i in range(r) for j in range(c)) else print("false")




                






if __name__ == "__main__":
    solve()
