class TrieNode:
    def __init__(self):
        self.children = {}
        self.index = -1
    
    def get_child(self, letter):
        if letter not in self.children:
            return None
        return self.children[letter]


class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word, index):
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.index = index

    def get_root(self):
        return self.root



class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

        res = [] ##list of valid words
        trie = Trie()
        for i in range(len(words)):
            trie.insert(words[i], i)
        
        ROW,COL = len(board), len(board[0])
        DIR = [(-1,0), (0,1), (1,0), (0,-1)]

        def dfs(row, col, node):
            #out of bounds
            if row < 0 or row >= ROW or col < 0 or col >= COL:
                return
            letter = board[row][col]
            if letter not in node.children:
                return 
            
            next_node = node.get_child(letter)
            if next_node.index >= 0:
                res.append(words[next_node.index])
                next_node.index = -1
            
            board[row][col] = "#" #so no traversal back to that node
            for dr, dc in DIR:
                dfs(row + dr, col + dc, next_node)
            board[row][col] = letter #backtrack
            
        

        for i in range(len(board)):
            for j in range(len(board[0])):
                dfs(i, j, trie.get_root())
        
        return res
