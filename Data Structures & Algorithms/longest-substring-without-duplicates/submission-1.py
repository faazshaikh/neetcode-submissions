class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        final = 0
        inthere = set()

        for r in range(len(s)):
            while s[r] in inthere:
                inthere.remove(s[l])
                l += 1
            inthere.add(s[r])
            final = max(final, r - l + 1)
        return final








  #      counter = 0
   #     finalCounter = 0
#
    #    for left in range(len(s)):
    #        counter = 1
    #        right = left + 1
#
      #      while right < len(s) and s[right] not in s[left:right]:
     #          counter += 1
       #         right += 1
        #
         #   finalCounter = max(counter, finalCounter)
        #
       #return finalCounter
            
