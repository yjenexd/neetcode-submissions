class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROW, COL = len(board), len(board[0])
        DIR = [(-1,0), (0,1), (1,0), (0, -1)]
        word_length = len(word)
        res = False

        def search(row, col, index):
            nonlocal res
            if index == word_length: #we have checked through the whole word
                res = True
                return
            if row < 0 or row >= ROW or col < 0 or col >= COL: #out of bounds return
                return 

            letter = board[row][col]
            if letter != word[index]: #if letter not equals the word we return
                return False
            else:
                board[row][col] = "#" 
                for dr, dc in DIR:
                    search(row + dr, col + dc, index + 1)
                board[row][col] = letter
                return 
                
            


        for i in range(ROW):
            for j in range(COL):
                search(i, j, 0)
        return res


        