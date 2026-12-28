"""
Problem
- since we're doing a line from top to bottom, there are len(wall[0]) amount of starting positions. 
- There is no overlap if
    - the current sum is == cur_sum of the row below it.
        - if the sum of the row below it goes over then there is overlap, so we scan the row below until we get the appropriate cur_sum or not.

Example 6 rows, all row's are 6 width
wall = [
    [1,2,2,1], (3, 4, 3, 1 ,4)
    [3,1,2],
    [1,3,2],
    [2,4],
    [3,1,2],
    [1,3,1,1]
]

(1)(1 1)(1 1)(1)
(1  1 1)(1)(1 1)
(1)(1 1  1)(1 1)
(1  1)(1 1 1  1)
(1 1  1)(1)(1 1)
(1)(1 1  1)(1)(1)

Strategy
- so a prefix sum of a row will tell you exactly where the cracks are in the brick. You would have to land exactly on that prefix in order to make it thru
- so then we can track the number of times a prefix appears in total, and that means those prefixes overlap and won't have to cross out
"""

class Solution:
    def leastBricks(self, wall: List[List[int]]) -> int:
        prefix_counts = {0:0}

        for bricks in wall:
            cur_sum = 0

            for i in range(len(bricks)-1):
                cur_sum += bricks[i]
                prefix_counts[cur_sum] = 1 + prefix_counts.get(cur_sum, 0)

        return len(wall) - max(prefix_counts.values())


        