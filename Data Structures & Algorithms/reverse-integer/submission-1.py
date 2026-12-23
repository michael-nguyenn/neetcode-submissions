"""
Problem
- Given an integer, need to reverse it, but if it goes outside the 32bit range
then return 0
"""

class Solution:
    def reverse(self, x: int) -> int:
        # 32-bit signed integer bounds
        INT32_MIN = -(1 << 31)  # -2,147,483,648
        INT32_MAX = (1 << 31) - 1  #  2,147,483,647

        is_neg = True if x < 0 else False
        x = x if x > 0 else x * -1
        rev_num = 0

        while x > 0:
            d = x % 10
            if rev_num > (INT32_MAX - d) // 10:
                return 0

            rev_num = (rev_num * 10) + d
            x //= 10

        if is_neg:
            if rev_num * -1 < INT32_MIN:
                return 0
            else:
                return rev_num * -1
        elif rev_num > INT32_MAX:
            return 0
        else:
            return rev_num

        
        