import sys



def solve():

    data = sys.stdin.read().split()

    n,t = map(int,data[:2])

    vals = list(map(int,data[2:]))

    found = {}

    for i,v in enumerate(vals):

        i_d  = found.get(t-v,None)

        if i_d is not None:

            print(i_d,i)
            return

        found[v] = i

    


if __name__ == "__main__":

    solve()


