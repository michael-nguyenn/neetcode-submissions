"""
Problem
- integer array and an integer k, need to see if good subarray or nah
    - len is at least 2
    - sum of the elements in the subarray is a multiple of k

Example [23, 2, 4, 6, 7] k = 6
- 23 % 6 = 5
- 25 % 6 = 1
- 29 % 6 = 5
- 35 % 6 = 5
- 42 % 6 = 0

Example [2, 4]

"""

class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        prefix_sum = {0: -1} # mod result -> earliest index 

        cur_sum = 0
        for i, num in enumerate(nums):
            cur_sum += num
            remainder = cur_sum % k
            if remainder in prefix_sum:
                if i - prefix_sum[remainder] > 1:
                    return True
            else:
                prefix_sum[remainder] = i
        
        return False
        