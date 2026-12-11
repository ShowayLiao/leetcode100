import sys


def solve()->None:

    data = sys.stdin.read().splitlines()

    if not data :
        return

    s = data[0]

    seen = {}

    left = 0

    best_lenth = 0

    for i,c in enumerate(s):

        while seen.get(c,0)>0:

            seen[s[left]]-=1

            left+=1

        seen[c] = seen.get(c,0)+1

        best_lenth = max(best_lenth,i-left+1)

    print(best_lenth)

        


        
    








if __name__ =="__main__":
    solve()