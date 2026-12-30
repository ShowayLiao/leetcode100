import sys



def solve()->None:

    data = sys.stdin.read().split()

    if not data:
        return

    n = int(data[0])

    if n==0:
        print(n)
        return

    found = {}

    for c in data[1:]:

        if found.get("".join(sorted(c)),[]):
            found["".join(sorted(c))].append(c)

        else:
            found["".join(sorted(c))] = [c]

    ans = []

    for v in found.values():
        ans.append(sorted(v))

    ans.sort()

    print(len(ans))

    for a in ans:
        print(*a)









if __name__ == "__main__":
    solve()