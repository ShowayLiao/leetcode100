import sys


def solve() -> None:
    _data = sys.stdin.read().split()

    s = _data[0]

    n = len(s)

    def dfs(i):

        res = ""

        num = 0

        while i<n:

            if s[i].isdigit():
                num = num*10+int(s[i])

            elif s[i]=="[":

                res_child,i = dfs(i+1)

                res += res_child*num

                num = 0

            elif s[i]=="]":

                return res,i

            else:

                res+=s[i]

            i+=1


        return res,i


    ans,_ = dfs(0)

    print(ans)








if __name__ == "__main__":
    solve()
