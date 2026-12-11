import sys


def solve() -> None:
    # TODO: 按 problem.md 读取输入并完成练习。
    
    data = sys.stdin.read().split()

    if not data:
        return

    m,n,t = list(map(int,data[:3]))

    it = iter(data[3:])

    matrix = []

    for i in range(m):

        matrix.append([])

        for j in range(n):
            matrix[-1].append(int(next(it)))


    row = 0

    col = n-1

    while col>-1 and matrix[row][col]>t:

        col-=1

    if col<0:
        print("false")
        return

    while row<m and matrix[row][col]!=t:

        row+=1

    if row>=m:
        print("false")
        return

    print("true")




if __name__ == "__main__":
    solve()
