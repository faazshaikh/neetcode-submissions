class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        dic = {}
        final = 0
        l = 0

        for r in range(len(s)):
            if s[r] not in dic:
                dic[s[r]] = 1
            else:
                dic[s[r]] += 1

            #while not a valid window
            #bring left pointer right, and decrement the dict key value

            windowLength = sum(dic.values())  
            highest = max(dic.values())      

            replacements = windowLength - highest
            
            while replacements > k and r > l:
                dic[s[l]] -= 1
                l += 1
                windowLength = sum(dic.values())  
                highest = max(dic.values())   
                replacements = windowLength - highest

            
            final = max(final, r - l + 1)
        
        return final

            


