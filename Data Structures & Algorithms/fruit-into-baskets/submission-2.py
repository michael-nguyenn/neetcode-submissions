"""
Problem
- Going left -> right to collect fruit into two baskets. 

Strategy
- We'll have a frequency map of size 2 type -> count
- Use a sliding window to extend the window as far as possible
- Once our window is invalid (len(freqs) > 2), we gotta shrink it until there is just one key left
- Keep res keeping track of the largest window we've seen while the window is valid
"""
class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        freqs = {}
        res = 0

        left = 0
        for right in range(len(fruits)):
            cur_fruit = fruits[right]
            
            # if adding a fruit requires more than 2 baskets, we need to shrink
            while cur_fruit not in freqs and len(freqs) >= 2:
                # shrink from the left side until there is just one type of fruit lef
                to_remove = fruits[left]

                freqs[to_remove] -= 1
                if freqs[to_remove] <= 0:
                    del freqs[to_remove]
                
                left += 1

            # at this point adding the fruit is safe, we add and count
            freqs[cur_fruit] = 1 + freqs.get(cur_fruit, 0)
            res = max(res, right - left + 1)
        
        return res

        