"""
Problem
- We're given a columnNumber, we have to return how it would appear in Excel Sheets

- so modding the number by 26 gives you the last digit, then we can floor by 26 to chop it off

"""

class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        res = []
        while columnNumber > 0:
            columnNumber -= 1
            last_digit = columnNumber % 26
            columnNumber //= 26
            res.append(chr(last_digit + ord('A')))
        
        res.reverse()
        return "".join(res)
        