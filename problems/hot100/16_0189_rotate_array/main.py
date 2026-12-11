import sys


def solve() -> None:
    # TODO: 按 problem.md 读取输入并完成练习。
    data = sys.stdin.read().split()

    if not data:
        return


    n,k = map(int,data[:2])

    k %= n

    vals = list(map(int,data[2:]))

    if k==0:
        print(*vals)
        return

    def reverse(left:int,right:int):

        while left<right:
            vals[left],vals[right] = vals[right],vals[left]
            left+=1
            right-=1

    reverse(0,n-1)

    reverse(0,k-1)

    reverse(k,n-1)

    print(*vals)


if __name__ == "__main__":
    solve()
