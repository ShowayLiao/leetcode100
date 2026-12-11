import sys

def solve()->None:

    data = sys.stdin.read().split()

    if not data:
        return

    n,t = map(int,data[:2])

    vals = list(map(int,data[2:]))

    prefix = {0:1}

    sum = 0

    ans = 0

    for v in vals:

        sum+=v

        ans+=prefix.get(sum-t,0)

        prefix[sum] = prefix.get(sum,0)+1



    print(ans)
        
            


        




if __name__ == "__main__":
    solve()