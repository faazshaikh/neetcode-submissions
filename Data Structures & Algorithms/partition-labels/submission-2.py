class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        dic = {}
        currPar = 0
        final = []
        count = 0

        for i in range(len(s)):
            dic[s[i]] = i

        currPar = dic[s[0]]
        for i in range(len(s)):
            count += 1
            if i < currPar:
                if dic[s[i]] > currPar:
                    currPar = dic[s[i]]
            if i == currPar:
                final.append(count)
                if i + 1 > len(s) - 1:
                    break
                else:
                    currPar = dic[s[i+1]]
                    count = 0
        
        return final





