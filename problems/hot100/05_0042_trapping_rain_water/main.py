import sys


def solve()->None:

    data = sys.stdin.read().split()

    if not data:
        return

    n = int(data[0])

    if n==0:
        print(0)
        return

    hs = list(map(int,data[1:]))

    left = 0

    right = n-1

    left_max = hs[left]

    right_max = hs[right]

    water = 0

    while left<right:

        if left_max<right_max:

            left+=1

            left_max = max(left_max,hs[left])

            water-=(hs[left]-left_max)

        else:

            right-=1

            right_max = max(right_max,hs[right])

            water-=(hs[right]-right_max)

    print(water)
        


if __name__ =="__main__":
    solve()