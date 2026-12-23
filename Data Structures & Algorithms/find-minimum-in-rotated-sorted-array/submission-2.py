class Solution:
    def findMin(self, nums: List[int]) -> int:

        left = 0
        right = len(nums) - 1

        while right >= left:
            mid = (left + right) // 2

            if left == right:
                return nums[left]
            
            elif nums[mid] < nums[right]:
                right = mid
            
            elif nums[mid] >= nums[left]:
                left = mid + 1
        
        return nums[0]




            
       




        