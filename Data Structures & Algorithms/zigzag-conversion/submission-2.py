"""
Problem
- G O O G L E I S H I R I N G

- rows = 4
G    I    N 
O  E S  I G
O L  H R 
G    I

create numRows arrays
[G, I, N]
[O, E, S, I, G]
[O, L, H, R] 
[G, I]

Loop through each char in 
go thru each row in matrix from (0 -> numRows - 1)
    - We can just append the char to it
then we go back up from (numRows - 2 to 1)
    - append char to it
we keep doing this pattern until we're out of characters

- how shall we do the loop structure?
    - so outter loop goes thru each char 
        - inner loop we can have some pointers pointing at the appropriate row_num
        - maybe a boolean flag describing which phase we're in and we can flip that phase

Complexity
- O(n) two passes through s, one to build the matrix, the other to build the result
- Space is the same since we're adding each char (we'll have numRows arrays with n chars split between all four)
"""


class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s

        zz_matrix = [[] for _ in range(numRows)]
        res = []
        
        """
            [G, I, N]
            [O, E, S, I, G]
            [O, L, H, R] 
            [G, I]
        """

        down_phase = True
        cur_idx = 0 # index of our zig zag matrix
        cur_char = 0 # index of our cur char in s
        while cur_char < len(s):
            if down_phase:
                zz_matrix[cur_idx].append(s[cur_char])
                cur_char += 1
                cur_idx += 1
                
                # we've just appended to the last row, and we need to move backwards now
                if cur_idx == numRows:
                    down_phase = False
                    cur_idx = numRows - 2
            else: # we're in the up phase
                if cur_idx <= 0:
                    down_phase = True
                    cur_idx = 0
                else:
                    zz_matrix[cur_idx].append(s[cur_char])
                    cur_idx -= 1
                    cur_char += 1
        
        for r in zz_matrix:
            for c in r:
                res.append(c)

        return "".join(res)

        