"""
Problem
- array of nums of size n
    - have to find all elements that appear more than [n/3] times

Strategy
- one pass thru to count the frequencies? 
- this would create at worst case 50k entries which isn't too bad
"""

class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        freqs = {}
        res = []

        for num in nums:
            freqs[num] = 1 + freqs.get(num, 0)
        
        for num, freq in freqs.items():
            if freq > len(nums) / 3:
                res.append(num)

        return res
        