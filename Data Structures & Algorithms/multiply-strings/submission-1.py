"""
Problem
- two non negative integers in the form of strings
- need to multiply them together without converting directly into integers...

Strategy
- we can't convert directly into integers but we can convert individuals chars into ints and multiply it out that wasy
- we can simulate multiplication, instead of rows on paper we use m+n columns to represent the power of 10, where 0th is 10^1, 1st is 10^1, etc etc.
"""

class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == '0' or num2 == '0':
            return '0'
            
        columns = [0] * (len(num1) + len(num2))
        num1 = num1[::-1]
        num2 = num2[::-1]

        # perform the multiplication without carry
        for i in range(len(num1)):
            first = ord(num1[i]) - ord('0')
            for j in range(len(num2)):
                second = ord(num2[j]) - ord('0')
                columns[i+j] += (first * second)

        # deal with the carry
        for i in range(len(columns)-1):
            columns[i+1] += columns[i] // 10
            columns[i] %= 10
            columns[i] = str(columns[i])

        columns[-1] = str(columns[-1])

        # now we have to reverse and return a trimmed string
        columns = columns[::-1]

        for i in range(len(columns)):
            if columns[i] != "0":
                return "".join(columns[i:])
