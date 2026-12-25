class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        # Method: we start with the max pile piles as the eating speed per hour
        # Then, if it's greater than if its less than than h, the total allocated hours were given
        # split the eating speed in half using binary search, and keep track what the lowest eating speed 
        # can be
        # k will be one of the numbers in pile
        
        left = 1
        right = max(piles)
        k = right
        tempCounter = 0

        while left <= right:
            tempCounter = 0
            mid = (left + right) // 2

            for num in piles:
                tempCounter += num // mid
                if num % mid != 0:
                    tempCounter += 1 
            
            if tempCounter > h:
                left = mid + 1
            elif tempCounter <= h:
                k = min(k, mid)
                right = mid - 1

        return k
        



        




