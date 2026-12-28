class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        dic = {0 : 1}
        res = 0
        currentSum = 0

        for num in nums:
            currentSum += num
            diff = currentSum - k
            if diff in dic:
                res += dic[diff]
            
            if currentSum not in dic:
                dic[currentSum] = 1
            else:
                dic[currentSum] += 1
        
        return res

