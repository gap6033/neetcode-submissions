class Solution:
    def __init__(self):
        self.rows = set()
        self.cols = set()
        self.left_upper = set()
        self.right_upper = set()
    

    def solveNQueens(self, n: int) -> List[List[str]]:
        curr_row = 0
        occupied = set()
        output = []
        pattern = []
        self.place_queen(n, pattern, curr_row, occupied, output)
        return output

    def place_queen(self, n, pattern, curr_row, occupied, output):
        if curr_row == n:
            output.append(pattern.copy())
            return
        curr_pattern = []
        for i in range(n):
            curr_pattern.append('.')
        
        for i in range(n):
            if self.can_place(curr_row, i):
                curr_pattern[i] = 'Q'
                pattern.append(''.join(curr_pattern))
                self.rows.add(curr_row)
                self.cols.add(i)
                self.left_upper.add(curr_row - i)
                self.right_upper.add(curr_row + i)
                self.place_queen(n, pattern, curr_row + 1, occupied, output)
                pattern.pop()
                self.rows.remove(curr_row)
                self.cols.remove(i)
                self.left_upper.remove(curr_row - i)
                self.right_upper.remove(curr_row + i)
                curr_pattern[i] = '.'

    
    def can_place(self, row, col):
            if row in self.rows:
                return False
            if col in self.cols:
                return False
            if row + col in self.right_upper:
                return False
            if row - col in self.left_upper:
                return False
            return True
            

        