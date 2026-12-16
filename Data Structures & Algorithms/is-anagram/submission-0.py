class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        charS = {}
        for letterS in s:
            if letterS in charS:
                charS[letterS] += 1
            else:
                charS[letterS] = 1

        charT = {}
        for letterS in t:
            if letterS in charT:
                charT[letterS] += 1
            else:
                charT[letterS] = 1

        if charS == charT:
            return True
        else:
            return False

                
                