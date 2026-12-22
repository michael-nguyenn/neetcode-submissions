"""
Problem
- Given a number, need to convert into roman numerals
- If value does not start with 4 or 9, select the symbal of the maximal value that can be subtracted from the input, append that symbol to the res, subtract its value, convert remainder to roman
    - 3501 -> 2501, 1501, 501, 1, 0
    - res = MMMDI
- If the value starts with 4 or 9, we use the subtractive form 
    - 4 is IV (one less than 5)
    - 9 is IX (one less than 10)
    - IV (4), IX (9), XL (40), XC (90), CD (400), CM (900)

Strategy
- we need to somehow isolate the first number or do we?
- if we always try the larger demonination first then we don't have to worry about special cases
- mapping from value to symbol we can create an array of 1,4,5,9,10 etc and use that to key into our dictionary
- Go until num == 0
    - go from the largest demonination, and subtract that from num, and appnd to res the roman letter

Complexity
- We're taking away the largest possible amount each iteration, in each iteration we worst case go O(13) aka O(1) thru denominations, and then O(1) to get the roman
"""
class Solution:
    def intToRoman(self, num: int) -> str:
        num_to_roman = {
            1000: "M",
            900: "CM",
            500: "D",
            400: "CD",
            100: "C",
            90: "XC",
            50: "L",
            40: "XL",
            10: "X",
            9: "IX",
            5: "V",
            4: "IV",
            1: "I"
        }

        demoninations = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
        res = []

        while num > 0:
            for denom in demoninations:
                if num - denom >= 0:
                    res.append(num_to_roman[denom])
                    num -= denom
                    break

        return "".join(res)
        