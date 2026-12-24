class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        
        total = sum(nums)
        leftCount = 0

        for i in range(len(nums)):

            rightCount = total - leftCount - nums[i]
            if rightCount == leftCount:
                return i
            leftCount += nums[i]


            
        return -1

        