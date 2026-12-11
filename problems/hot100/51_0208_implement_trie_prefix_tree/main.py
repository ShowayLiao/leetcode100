import sys

class TrieNode:

    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:

    def __init__(self):
        self.root = TrieNode()


    def insert(self,word):

        node = self.root

        for ch in word:

            child = node.children.get(ch,None)

            if child is None:

                child = TrieNode()

                node.children[ch] = child

            node = child

        node.is_end= True


    def search(self,word):

        node = self.root

        for ch in word:

            child = node.children.get(ch,None)

            if child is None:

                return False


            node = child

        if node.is_end:
            return True

        else:

            return False


    def startsWith(self,word):

        node = self.root

        for ch in word:

            child = node.children.get(ch,None)

            if child is None:

                return False


            node = child

        return True




def solve():

    _data = sys.stdin.read().split()

    q = int(_data[0])

    trie = Trie()

    for i in range(1,2*q+1,2):

        if _data[i] in "insert":

            trie.insert(_data[i+1])


        elif _data[i] in "search":

            print("true") if trie.search(_data[i+1]) else print("false")


        elif _data[i] in "startsWith":

            print("true") if trie.startsWith(_data[i+1]) else print("false")





        

            

                






if __name__ == "__main__":
    solve()
