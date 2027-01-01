class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = None

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.endOfWord = True
            

    def search(self, word: str) -> bool:
        def dfs(string, node):
            if string == "" and node.endOfWord:
                return True
            elif node.endOfWord:
                return False
            
            c = string[0]
            
            if c == ".":
                for child in node.children.values():
                    return dfs(string[1:], child)
            else:
                if c not in node.children:
                    return False
                return dfs(string[1:], node.children[c])
        
        return dfs(word, self.root)
            
        
