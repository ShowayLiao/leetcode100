import sys


def solve() -> None:
    _data = sys.stdin.read().split()

    r,c = map(int,_data[:2])

    matrix = []

    for i in range(r):

        matrix.append([])

        for j in range(c):

            matrix[-1].append(int(_data[2+i*c+j]))

    t = int(_data[-1])

    top = 0

    bottom = r-1


    while top<bottom:

        mid = (top+bottom)//2

        if matrix[mid][-1]>=t:

            bottom = mid


        else:

            top = mid+1

    left = 0

    right = c-1


    while left<right:

        mid = (left+right)//2

        if matrix[top][mid]>=t:
            right = mid

        else:

            left = mid+1


    if matrix[top][left]!=t:
        print("false")

    else:

        print("true")

            
            


if __name__ == "__main__":
    solve()
