"""
Strategy
- from the right side, find the first i where num[i] < num[i + 1] (the pivot)
- from the right, find the first number bigger than nums[i] and swap them
- reverse everything after i

         0, 1, 2, 3, 4, 5, 6
Example [2, 4, 1, 7, 5, 3, 3]
- the next permutation should be [2, 4, 3, 1, 3, 5, 7]

- from the right side find the first i -> 2 is our pivot
- from the right side find the first larger than, 6 is larger so then swap 1 and 3
    - [2, 4, 3, 7, 5, 3, 1]
- then reverse to end up with [2, 4, 3, 1, 3, 5, 7]

"""
class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        # find the pivot by going backwards thru nums
        pivot = len(nums) - 2 # start on the second last element
        while pivot >= 0 and nums[pivot] >= nums[pivot + 1]:
            pivot -= 1

        # if our pivot ends up at the front we just have to reverse it later
        if pivot >= 0:
            # find the first larger element than our pivot
            for i in range(len(nums)-1, pivot, -1):
                if nums[i] > nums[pivot]:
                    nums[pivot], nums[i] = nums[i], nums[pivot]
                    break

        # now we can reverse from pivot + 1
        left, right = pivot+1, len(nums)-1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1

        return nums

        
        