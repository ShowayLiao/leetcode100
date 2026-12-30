import sys

def solve()->None:

    data = sys.stdin.read().split()

    n = int(data[0])

    vals = list(map(int,data[1:]))

    vals.sort()

    ans = []

    for i,v in enumerate(vals):

        if i>0 and v==vals[i-1]:
            continue

        left = i+1

        right = n-1

        t = -v

        while left<right:

            total = vals[left]+vals[right]

            if total==t:

                ans.append((v,vals[left],vals[right]))

                left+=1

                right-=1

                while left<right and vals[left]==vals[left-1]:
                    left+=1

                while left<right and vals[right]==vals[right+1]:

                    right-=1

            elif total<t:

                left+=1

            else:
                right-=1

    print(len(ans))
    if len(ans)>0:
        for a in ans:
            print(*a)
        


            


    








if __name__ =="__main__":
    solve()