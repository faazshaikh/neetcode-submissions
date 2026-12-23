class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:

        left = 0
        right = 0
        count = 0
        final = float('inf')

        while left <= right:

            while count < target and right <= len(nums) - 1:
                count += nums[right]
                right += 1

            if count < target:
                break
            
            final = min(final, right - left)

            count -= nums[left]
            left += 1 
        
        if final == float('inf'):
            return 0
        else:
            return final


        