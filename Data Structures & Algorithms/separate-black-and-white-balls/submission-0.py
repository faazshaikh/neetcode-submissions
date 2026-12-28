class Solution:
    def minimumSteps(self, s: str) -> int:
        # first we need to see how many 1's we encounter before a 0, this will tell us # of swaps needed

        swapsNeeded = 0
        final = 0

        for i in range(len(s)):
            if s[i] == "1":
                swapsNeeded += 1
            
            if s[i] == "0":
                final += swapsNeeded

        
        return final


