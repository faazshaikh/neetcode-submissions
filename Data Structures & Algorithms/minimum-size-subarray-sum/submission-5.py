class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        
        # Subarray + only positve integers = sliding window

        count = 0
        left = 0
        final = float("inf")

        for i in range(len(nums)):
            count += nums[i]
            while count >= target:
                final = min(final, i - left + 1 )
                count -= nums[left]
                left += 1
            

        if final == float("inf"):
            return 0
        
        return final