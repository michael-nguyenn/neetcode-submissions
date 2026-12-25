class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s

        zz_matrix = [[] for _ in range(numRows)]
        row, direction = 0, 1

        for c in s:
            zz_matrix[row].append(c)
            row += direction

            if row == 0 or row == (numRows - 1):
                direction *= -1
        
        res = []
        for r in zz_matrix:
            res.extend(r)

        return "".join(res)
        