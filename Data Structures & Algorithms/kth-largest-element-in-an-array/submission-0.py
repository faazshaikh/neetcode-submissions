import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = [] 
        for num in nums:
            heap.append(-num)
        
        heapq.heapify(heap)

        largest = 0

        for i in range(k):
            largest = -heapq.heappop(heap)
        
        return largest

        