import sys


def solve() -> None:
    # TODO: 按 problem.md 读取输入并完成练习。
    data = sys.stdin.read().split()

    if not data:
        return

    n = int(data[0])

    vals = list(map(int,data[1:]))

    ans = []

    a = 1

    for i in range(n):

        ans.append(a)

        a*=vals[i]

    a = 1

    for i in range(n-1,-1,-1):
        ans[i]*=a
        a*= vals[i]

    print(*ans)


if __name__ == "__main__":
    solve()
