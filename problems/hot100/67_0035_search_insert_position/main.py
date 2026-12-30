import sys


def solve() -> None:
    _data = sys.stdin.read().split()

    n,t = map(int,_data[:2])

    vals = list(map(int,_data[2:]))

    left = 0

    right = n

    while left<right:

        mid = (left+right)//2

        if vals[mid]>=t:

            right = mid

        else:

            left = mid+1

    print(left)


if __name__ == "__main__":
    solve()
