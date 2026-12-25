"""
Problem
- nums array, and integer k, see how many non-empty subarrays have a sum divisible by k

Strategy
0  [4, 5, 0, -2, -3, 1]
-1 [4, 4, 4,  2,  4, 0]

[4, 5 0, -2, -3, 1] whole array is 0
[5], repeats since index 0, so (1 - 0)  = [5]
[5, 0], repeats since index 0, so (2 - 0) = [5, 0]
[5, 0, -2, -3] since index 0 so (4 - 0) = []
[0, -2, -3] also repeats 
[0] also repeats
[-2, -3] also repeats

- That means we have to map the modulus to the number of times we've seen this mod, and then if we run into a new sum that mods k, then we increment the count and add that count to res
- if we haven't seen the mod, we just add it without incrementing res
Example nums = [4,5,0,-2,-3,1], k = 5
- found [5], [0], [5, 0], [5, 0, -2, -3], [0, -2, -3], [-2, -3]
{0: 1, 4: 3, 2: 1}

i = 0 num = 4 sum = 0
    - sum += 4, sum % 5 = 4, not in map, add to map
i = 1 num = 5 sum = 4
    - sum += 5, sum % 5 = 4, in map, we increment res by count (1), then increment count
i = 2 num = 0 sum = 9
    - sum += 0, sum % 5 = 4, in map, we increment res by (2), then increment count
i = 3 num = -2, sum = 9
    - sum += (-2), sum % 5 = 2, not in map, add to map
i = 4 num = -3, sum = 7
    - sum += (-3), sum % 5 = 4, in map, we increment by (3)
i = 5 

Time complexity:
- O(n), we're going thru each element just once
- O(k), we're producing at most k keys (0, k-1)
"""

class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        prefix = {0: 1} # mod -> count
        res = 0
        
        cur_sum = 0
        for num in nums:
            cur_sum += num
            cur_mod = cur_sum % k

            if cur_mod in prefix:
                res += prefix[cur_mod]
                prefix[cur_mod] += 1
            else:
                prefix[cur_mod] = 1

        return res
        