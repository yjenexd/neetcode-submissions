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
        

    def search(self, word: str) -> bool: ##string slicing is O(n) which is inefficient; O(n) as we have to check through each letter, and as at most 2 "." there are k x k possible calls of the recursive dfs function which takes O(n) each
        def dfs(node: TrieNode, index, word):
            if index == len(word):
                return node.is_end_of_word
            elif not TrieNode:
                return False
            elif word[index] == ".":
                bool_res = False
                for k in node.children:
                    bool_res = bool_res or dfs(node.children[k], index + 1, word)
                return bool_res
            elif word[index] in node.children:
                return dfs(node.children[word[index]], index + 1, word)
            else:
                return False   
        return dfs(self.root, 0, word)
