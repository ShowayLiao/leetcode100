import sys


def solve() -> None:
    _data = sys.stdin.read().split()

    n = int(_data[0])

    vals = list(map(int,_data[1:]))

    left = 0

    right = n-1

    while left<right:

        mid = left+(right-left)//2

        if vals[mid]<vals[-1]:

            right = mid

        else:

            left = mid+1


    print(vals[left])
    




if __name__ == "__main__":
    solve()
