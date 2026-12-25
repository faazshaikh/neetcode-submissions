class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        # the max weight compacity of the ship is sum(weights)
        # the most minimal weight for each day will be the max of weights, as anything below that will 
        # not be able to carry max(weights)

        # [1,2,3,4,5]
        # [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]


        left = max(weights)
        right = sum(weights)
        day = 1
        temp = 0
        final = right

        while left <= right:
            
            mid = (left + right) // 2

            for weight in weights:
                temp += weight
                if temp > mid:
                    temp = 0
                    temp += weight
                    day += 1
            
            if day > days:
                left = mid + 1
            else:
                final = min(final, mid)
                right = mid - 1
            
            day = 1
            temp = 0
        
        return final 

