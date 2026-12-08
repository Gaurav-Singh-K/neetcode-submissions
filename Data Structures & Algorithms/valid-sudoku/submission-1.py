class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n = len(board)

        for i in range(n):
            s = set()
            for j in range(n):
                if board[i][j] != "." and board[i][j] in s:
                    return False
                s.add(board[i][j])

        for i in range(n):
            s = set()
            for j in range(n):
                if board[j][i] != "." and board[j][i] in s:
                    return False
                s.add(board[j][i])

        for r in range(0, 9, 3):
            for c in range(0, 9, 3):
                st = set()

                for i in range(r, r + 3):
                    for j in range(c, c + 3):
                        if board[i][j] != "." and board[i][j] in st:
                            return False
                        st.add(board[i][j])
        return True    
        