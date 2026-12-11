import sys


def solve() -> None:
    # TODO: 按 problem.md 读取输入并完成练习。
    
    data = sys.stdin.read().split()

    if not data:
        return


    n = int(data[0])

    it = iter(data[1:])

    matrix = []

    for i in range(n):

        matrix.append([])

        for j in range(n):

            matrix[-1].append(int(next(it)))


    for i in range(n):
        for j in range(i):

            matrix[i][j],matrix[j][i] = matrix[j][i],matrix[i][j]

    for i in range(n):
        for j in range(n//2):

            matrix[i][j],matrix[i][n-1-j] = matrix[i][n-1-j],matrix[i][j]


    for a in matrix:
        print(*a)





if __name__ == "__main__":
    solve()
