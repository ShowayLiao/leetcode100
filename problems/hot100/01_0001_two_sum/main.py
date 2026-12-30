import sys



def solve():

    data = sys.stdin.read().split()

    n,t = map(int,data[:2])

    vals = list(map(int,data[2:]))

    found = {}

    for i,v in enumerate(vals):

        ib = found.get(t-v,None)

        if ib is not None:
            print(ib,i)
            return

        found[v] = i
        
    


if __name__ == "__main__":

    solve()


