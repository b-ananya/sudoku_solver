from datetime import datetime
from typing import List
from math import sqrt

# Generic Sudoku Solver
# ******************************
# A sudoku puzzle is one such that given a set of unique characters, each row, column, and 
# square grid can only have 1 each character. See https://masteringsudoku.com/sudoku-rules-beginners/
# for more information on how to play.
#
# Your job is to write a solver that takes a sudoku puzzle and fills in all the characters correctly.
# Puzzles for this assignment use any characters, not just traditional numbers 1-9, and the
# size can vary/is not always 9x9 (but side length will always be a square number). Spots that are not
# filled in have None in them.
#
# Tips:
# - Sets are your friend! Checking to see if something is in a set is an O(1) lookup. Leverage that
#   efficiency to make your code run within the hidden test case time limit.
# - It is worthwhile to consider what you should initialize before starting your recursive algorithm
#   (increased complexity inside your recursive calls can be really bad for efficiency!)
# - If you are not sure where to start, use previous backtracking exercises for inspiration (N-queens/ratmaze)
# 
# Extensions: 
# 1) If you are backtracking in empty cell order, try optimizing the solver by finding more optimal empty 
#    cells to use for your subsequent recursive calls. See how fast you can get the 16x16 test to finish!:)
#    Uncomment the 16x16 advanced test to put things to the test (see if you can get it to run in under 5s)
# 2) Use tkinter to put a UI around the solver, where you can type in your own puzzles to solve!
# 3) Write a Sudoku puzzle creator

class SudokuSolver:

    # Constructor
    # ************************
    # cell_options param might look like ["W", "L", "F", "S", "T", "R", "N", "G", "P"]
    # The size of the grid will always be the length of cell_options  
    def __init__(self, cell_options:List[str]) -> None:
        self.cell_options = set()
        self.cell_options.update(cell_options)
        self.rows = []
        self.cols = []
        self.boxes = [[]]
        self.empty_cells = []
        pass
    
    # solve
    # *************************
    # Takes a sudoku grid with some values filled in (2D array) and returns a solution grid 
    # with all cells filled in (also a 2D array).  Empty cell values are None.
    #
    # Reminder: Don't change this function signature. This is a "wrapper" that is called by the test. 
    # Modify solve_recursive to include needed parameters, and call that inside this function.   
    def solve(self, grid:List[List[str]]) -> List[List[str]]:

        self.rows = self.get_rows(grid)
        self.cols = self.get_cols(grid)
        self.boxes = self.get_boxes(grid)
        self.empty_cells = self.find_all_None(grid)
        if len(self.empty_cells) != 0:
            pos = self.empty_cells[0]
            answer = self.solve_recursive(grid)
            return answer
        else:
            return grid

    # A recursive function used to solve the puzzle. This is NOT used by any test cases, so 
    # modify parameters to include whatever you need!
    def solve_recursive(self, grid:List[List[str]]) -> List[List[str]]:
        if len(self.empty_cells) == 0:
            return grid

        pos = self.empty_cells[len(self.empty_cells) - 1]
        row = pos[0]
        col = pos[1]

        options = self.cell_options - self.rows[row] - self.cols[col] - self.boxes[int(row/sqrt(len(grid)))][int(col/sqrt(len(grid)))]
        for option in options:
            #if self.check_row_and_column(self.rows, self.cols, row, col, option) and self.check_box(self.boxes, len(grid), option, row, col):
                #choose
                grid[row][col] = option
                self.rows[row].add(option)
                self.cols[col].add(option)
                self.boxes[int(row/sqrt(len(grid)))][int(col/sqrt(len(grid)))].add(option)
                self.empty_cells.pop(len(self.empty_cells) - 1)

                #explore
                if len(self.empty_cells) == 0:
                     return grid
                new_grid = self.solve_recursive(grid)

                #unchoose
                if new_grid is not None:
                    return new_grid
                #if new_grid == None:
                else:
                    grid[row][col] = None
                    self.rows[row].remove(option)
                    self.cols[col].remove(option)
                    self.boxes[int(row/sqrt(len(grid)))][int(col/sqrt(len(grid)))].remove(option)
                    self.empty_cells.append(pos)
        return None    

    #helper methods

    def check_row_and_column(self, rows:List[set], cols:List[set], row, col, character) -> bool:
        if character in rows[row]:
            return False
        if character in cols[col]:
            return False
        return True

    def check_box(self, boxes, grid_len, character, r_pos, c_pos):
        row = int(r_pos/sqrt(grid_len))
        col = int(c_pos/sqrt(grid_len))
        if character in boxes[row][col]:
            return False
        return True
    
    def find_all_None(self, grid):
        empty = []
        for row in range (len(grid)):
            for col in range (len(grid)):
                if grid[row][col] == None:
                    pos = []
                    pos.append(row)
                    pos.append(col)
                    empty.append(pos)
        
        return empty
    
    def get_rows(self, grid) -> List[set]:
        rows = [None] * len(grid)
        for row in range (len(grid)):
            r = set()
            for col in range (len(grid)):
                r.add(grid[row][col])
            rows[row] = r
        
        return rows
    
    def get_cols(self, grid) -> List[set]:
        cols = [None] * len(grid)
        for col in range (len(grid)):
            c = set()
            for row in range (len(grid)):
                c.add(grid[row][col])
            cols[col] = c
        
        return cols

    def get_boxes(self, grid):
        box_size = int(sqrt(len(grid)))
        boxes = [[None]*box_size for i in range(box_size)]

        for row in range (box_size):
            for col in range (box_size):
                boxes[row][col] = set()
                for r in range (row*box_size, row*box_size + box_size):
                    for c in range (col*box_size, col*box_size + box_size):
                        boxes[row][col].add(grid[r][c])
        
        return boxes