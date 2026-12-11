class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.is_end_of_word = True    
        

    def search(self, word: str) -> bool:
        def dfs(node: TrieNode, word):
            if not word:
                return node.is_end_of_word
            elif not TrieNode:
                return False
            elif word[0] == ".":
                bool_res = False
                for k in node.children:
                    bool_res = bool_res or dfs(node.children[k], word[1::])
                return bool_res
            elif word[0] in node.children:
                return dfs(node.children[word[0]], word[1::])
            else:
                return False   
        return dfs(self.root, word)
