import sys

class stack:

    def __init__(self):

        self.stack = []

    def push(self,v):

        if self.stack:
            _,min_v = self.stack[-1]

        else:
            min_v = float("inf")
        self.stack.append((v,min(min_v,v)))

    def pop(self):

        v,_ = self.stack.pop()

        return v

    def top(self):

        v,_ = self.stack[-1]

        return v

    def getMin(self):

        _,v = self.stack[-1]

        return v

        




def solve() -> None:
    _data = sys.stdin.read().split()

    Stack = stack()

    k = int(_data[0])

    it = iter(_data[1:])

    for _ in range(k):

        op = next(it)

        if op == "push":

            val = next(it)

            Stack.push(int(val))

        elif op == "getMin":

            print(Stack.getMin())

        elif op == "pop":

            Stack.pop()

        elif op == "top":

            print(Stack.top())

        



if __name__ == "__main__":
    solve()
