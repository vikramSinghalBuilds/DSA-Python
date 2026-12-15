class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left = 0
        right = len(numbers)-1
        while left<right:
            curSum = numbers[left]+numbers[right]
            if curSum == target:
                return [left+1, right+1]
            elif curSum < target:
                left+=1
            else:
                right-=1
        return []

        # note: python doesn't support ++left or --right, --right in python become -(-right) so eventually right and no change
        # note is operator is used to copy 2 objects so use == for comparing primitive values