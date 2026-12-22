"""
Problem
- Palindrome is when something reads the same forward and backwards.
- Typically you use two pointers, left and right and move them in towards each other
- You move them until the two pointers meet so (left < right) if they meet it's the same char anyway
- How do we do this on a pure integer?
- modding 10 gives the last digit and flooring 10 gets rid of the digit

Strategy
- We can't use two pointers, but we can rebuild the number and compare the numbers with one another.
- Anything less than 0 will be False straight up
- We'll need a copy of x first
- Then we peel off one digit at a time
- Since we're reversing the number, the LSD becomes the MSB, and we multiply by 10 each time to make space
"""

class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False

        copy = x
        new_x = 0

        while copy > 0:
            new_x = (new_x * 10) + (copy % 10)
            copy //= 10

        return new_x == x