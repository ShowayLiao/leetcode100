import sys


def solve() -> None:
    # TODO: 按 problem.md 读取输入并完成练习。
    data = sys.stdin.read().split()

    if not data:

        return


    m,n = map(int,data[:2])

    it = iter(data[2:])

    matrix = []

    for i in range(m):

        matrix.append([])

        for j in range(n):

            matrix[-1].append(int(next(it)))

    top = 0

    left = 0

    right = n-1

    bottom = m-1

    ans = []

    while top <= bottom and left<=right:

        for j in range(left,right+1):

            ans.append(matrix[top][j])

        top+=1

        if top>bottom:
            continue

        for i in range(top,bottom+1):

            ans.append(matrix[i][right])

        right-=1

        if right<left:
            continue

        for j in range(right,left-1,-1):

            ans.append(matrix[bottom][j])

        bottom-=1

        for i in range(bottom,top-1,-1):

            ans.append(matrix[i][left])

        left+=1


    print(*ans)

        






if __name__ == "__main__":
    solve()
