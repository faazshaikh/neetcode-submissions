class Solution:
    def findMin(self, nums: List[int]) -> int:

        left = 0
        right = len(nums) - 1

        # Method 1: have 2 while lopps, 1 if left <= right, and 2 if right <= left

        # Method 2: see where nums[mid] > nums[right], then nums[right] is our min value :)

        while right >= left:
            mid = (left + right) // 2

            if left == right:
                return nums[left]
            
            elif nums[mid] < nums[right]:
                right = mid
            
            elif nums[mid] >= nums[left]:
                left = mid + 1
        
        return nums[0]





            # if nums[mid] == nums[right]:
            #     return nums[0]

            # elif nums[mid] > nums[mid + 1]:
            #     return nums[right]
            
            # elif nums[mid] < nums[mid + 1]:
            #     left = mid + 1

            
       




        