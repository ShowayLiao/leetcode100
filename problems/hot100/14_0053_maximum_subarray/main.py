import sys


def solve() -> None:
    # TODO: 按 problem.md 读取输入并完成练习。
    
    data = sys.stdin.read().split()

    if not data:
        return

    n = int(data[0])

    vals = list(map(int,data[1:]))

    dp = [0 for _ in range(n)]

    dp[0] = vals[0]

    ans = dp[0]

    for i in range(1,n):

        dp[i] = max(dp[i-1]+vals[i],vals[i])

        ans = max(ans,dp[i])

    print(ans)
        


if __name__ == "__main__":
    solve()
