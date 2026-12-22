class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return 0

        res = 0
        mapping = {0: -1} # running sum and first idx it was found

        cur_sum = 0
        for i in range(len(nums)):
            # 1s we add, 0s we subtract 1
            if nums[i] == 0:
                cur_sum -= 1
            else: # we have a 1
                cur_sum += 1

            # now we see if we've encountered this sum before
            # we we did that means whatever was inbetween is balanced
            if cur_sum in mapping:
                res = max(res, i - mapping[cur_sum])
            else:
                mapping[cur_sum] = i

        return res

        
