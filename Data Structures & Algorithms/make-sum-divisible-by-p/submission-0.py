"""
Problem
- array of numbers, need to remove smallest subarray (empty is pos) so that the sum is now divisible by p (sum % p == 0)

Strategy
- so after getting the total sum of our array, we'll have one remainder r, (provided it's not 0), we look to remove the smallest subarray whose sum has the same remainder r.
- so now we're looking for a subarray with a specific remainder r
- if the current prefix has remainder curSum
"""
class Solution:
    def minSubarray(self, nums: List[int], p: int) -> int:
        total = sum(nums)
        remain = total % p
        
        if remain == 0:
            return 0

        res = len(nums)
        cur_sum = 0
        r_to_idx = {0:-1}

        for i, num in enumerate(nums):
            cur_sum = (cur_sum + num) % p
            prefix = (cur_sum - remain + p) % p
            if prefix in r_to_idx:
                length = i - r_to_idx[prefix]
                res = min(res, length)
            
            r_to_idx[cur_sum] = i

        return -1 if res == len(nums) else res
        