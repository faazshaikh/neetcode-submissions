class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #for each word in the input list we put it the chars in dic as a value

        #then we sort the vlaue dictonary

        #then we see which lists r the same

        dic = {}
        final = []

        for word in strs:
            new = "".join(sorted(word))
            if new not in dic:
                dic[new] = []
                dic[new].append(word)
            else:
                dic[new].append(word)
                
        for value in dic.values():
            final.append(value)
        
        return final




