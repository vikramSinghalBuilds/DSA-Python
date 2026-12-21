class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        slow = 0
        for fast in range(len(nums)):
            if nums[fast] != 0:
# in python this statement swaps, first rhs is evaluated then rhs values are assigned in same order to lhs variables. internally python uses extra variables to swap these 2 values
                nums[fast], nums[slow] = nums[slow], nums[fast]
                slow+=1
        