import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}
        final = []
        occ = []
        for num in nums:
            if num not in dic:
                dic[num] = 1
            else:
                dic[num] += 1
        
        for key, value in dic.items():
            final.append((-value, key))
        
        heapq.heapify(final)
        
        for i in range(k):
            largest = heapq.heappop(final)
            occ.append(largest[1])
        
        return occ

        


        