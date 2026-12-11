import sys


def solve() -> None:
    # TODO: 按 problem.md 读取输入并完成练习。
    
    data = sys.stdin.read().split()

    if not data:
        return

    m,n = map(int,data[:2])

    matrix = []

    it = iter(data[2:])

    for i in range(m):

        matrix.append([])

        for j in range(n):

            matrix[-1].append(int(next(it)))


    first_row_zero = any(matrix[0][j]==0 for j in range(n))

    first_col_zero = any(matrix[i][0]==0 for i in range(m))


    for i in range(1,m):
        for j in range(1,n):

            if matrix[i][j]==0:
                matrix[i][0],matrix[0][j] = 0,0

    for i in range(1,m):

        if matrix[i][0]==0:

            for j in range(1,n):

                matrix[i][j] = 0

    for j in range(1,n):

        if matrix[0][j]==0:


            for i in range(1,m):

                matrix[i][j] = 0


    if first_row_zero:
        for j in range(n):
            matrix[0][j] = 0


    if first_col_zero:
        for i in range(m):
            matrix[i][0] = 0

    for a in matrix:

        print(*a)


            


    


if __name__ == "__main__":
    solve()
