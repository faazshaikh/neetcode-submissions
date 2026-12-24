class Solution:
    def pivotIndex(self, nums: List[int]) -> int:

        total = sum(nums)
        leftCount = 0

        for i in range(len(nums)):

            right = total - leftCount - nums[i]

            if leftCount == right:
                return i
            
            leftCount += nums[i]
            
        return -1