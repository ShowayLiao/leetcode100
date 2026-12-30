import sys


def solve() -> None:
    _data = sys.stdin.read().split()

    n,t = map(int,_data[:2])

    vals = list(map(int,_data[2:]))

    left = 0

    right = n-1

    while left<right:

        mid = (left+right)//2

        if vals[mid]<=vals[-1]:
            right = mid

        else:

            left = mid+1


    if vals[left]<=t<=vals[-1]:

        right = n-1

    else:

        left = 0


    while left<right:

        mid = (left+right)//2

        if vals[mid]>=t:

            right = mid

        else:

            left = mid+1

    if vals[left]!=t:

        print(-1)

    else:
        print(left)



if __name__ == "__main__":

    solve()
