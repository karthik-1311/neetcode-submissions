class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            seen=set()
            for j in range(9):
                num = board[i][j]
                if num == ".":
                    continue
                if num in seen:
                    return False
                seen.add(num)
        for j in range(9):
            seen2=set()
            for k in range(9):
                num = board[k][j]
                if num == ".":
                    continue 
                if num in seen2:
                    return False
                seen2.add(board[k][j])
        for i in range(0,9,3):
            for j in range(0,9,3):
                seen=set()

                for k in range(3):
                    for m in range(3):
                        num=board[i+k][j+m]
                        if num == ".":
                            continue
                        if num in seen:
                            return False
                        seen.add(num)
            

               

               
        return True
       
