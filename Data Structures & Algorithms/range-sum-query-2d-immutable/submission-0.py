"""
Problem
- Given a 2D matrix of integers
- sumRegion
    - sum of elements in the matrix defined by upper left corner and lower right corner

Strategy
- (2, 1, 4, 3)
    - bounds of our array is (2, 1) -> (2, 3), (r1, c1) -> (r1, c2)
    - so we loop from r1 to r2+1 [2, 5), and then in each row we get the sum from c1 to c2+1 [1, 4)

- Given a single row [3, 0, 1, 4, 2] -> [3, 3, 4, 8, 10] (prefix sums)
    - if we wanted [0, 1, 4] we would do 8 - 3 so we do prefix[r][c2] - prefix[r][c1 - 1] if c1 > 0 else we can just do prefix[r][c2]

Complexity
- __init__ has a O(m*n) for time and space, since we're storing a same dimension 2D array as matrix.
- sumRegion would be O(row2-row1) so O(m) pretty much aka O(1) since m is capped at 200
"""

class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.matrix = matrix
        self.prefix = self.initialize_prefix()
        

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        cur_sum = 0

        for r in range(row1, row2+1):
            cur_sum += self.prefix[r][col2] - self.prefix[r][col1 - 1] if col1 > 0 else self.prefix[r][col2]
             
        return cur_sum
    
    def initialize_prefix(self):
        prefix_matrix = []
        for row in self.matrix:
            cur_sum = 0
            prefix_row = []
            # go thru each number and fill add in the sum
            for num in row:
                cur_sum += num
                prefix_row.append(cur_sum)
            # then add it to the prefix_matrix
            prefix_matrix.append(prefix_row)
        
        return prefix_matrix
            
        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)