"""
Problem
- Given an array of integers representing the height of a bar
- the area of a rectangle is represented by

Strategy
- need to find the area of the current bar as if this were the shortest bar
- current index (r) is the left bounds, and each stack member will hold their height + their left bound
- we use a monotonically increasing stack, anytime we get a smaller element we pop from the stack, calculate the area of that element, then the element at right inherits the bounds of the largest element popped
    - this works because every element in the stack before the pop should be larger than the element itself.
- At the end, all the reamining elements will form a rectangle with len-1 as a bound

Example 1
i = 0, stack []
- there are no elements in the stack so we add (7, 0) 
i = 1, stack [(7,0)]
- element is < top of the stack, we inherit 0 and we add (1, 0)
i = 2, stack [(1, 0)]
- element 7 is >= top so we add (7, 2)
i = 3, stack [(7,2), (1, 0)]
- element 2 is < top of the stack so we pop and inherit 2, and add (2, 2)
i = 4, stack [(2, 2), (1, 0)]
- element 2 is >= top so we add (2, 4)
i = 5, stack [(2, 4), (2, 2), (1, 0)]
- element 4 is >= top so we add (4, 5)
loop done stack [(4, 5), (2, 4), (2, 2), (1, 0)]
Now we loop thru each element of the stack and do len(heights) - index * height
- 6 - 5 * 4 = 4
- 6 - 4 * 2 = 4
- 6 - 2 * 4 = 8
- 6 - 0 * 4 = 6

"""

class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        res = 0
        stack = [] # (height, left_idx)

        for i, height in enumerate(heights):
            left_idx = i
            # keep popping until all elements in stack are smaller than current
            while stack and height < stack[-1][0]:
                h, left = stack.pop()
                res = max(res, (i-left)*h)
                left_idx = left
            
            # then we add the current element with the inherited
            stack.append((height, left_idx))
        

        for height, left in stack:
            res = max(res, (len(heights)-left)*height)

        return res
                



        