class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        check = {}
        final = []

        for i in range(len(nums)):
            if nums[i] not in check:
                check[nums[i]] = [i]
            else:
                check[nums[i]].append(i)
                
        
        for i in range(len(nums)):
            value = target - nums[i]
            
            if value in check:
                for j in check[value]:
                    if i == j:
                        break
                    if i < j:
                        final.append(i)
                        final.append(j)
                        return final
                    else:
                        final.append(j)
                        final.append(i)
                        return final


        return final