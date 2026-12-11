import sys


def solve() -> None:
    # TODO: 按 problem.md 读取输入并完成练习。

    data = sys.stdin.read().split()

    if not data:
        return

    n = int(data[0])

    left = None

    right = None

    vals = sorted([(int(data[i]),int(data[i+1])) for i in range(1,2*n+1,2)])

    ans = []

    for a in vals:

        cl,cr = a

        if left is None:
            left = cl
            right = cr
            continue

        if cl<=right:
            if cr>right:
                right = cr

        else:

            ans.append((left,right))

            left = cl
            right = cr


    ans.append((left,right))

    print(len(ans))


    for a in ans:
        print(*a)









if __name__ == "__main__":
    solve()
