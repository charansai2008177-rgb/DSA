class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
       
        if len(strs)==0:
            return ""
        if len(strs)==1:
            return strs[0]
        
        target = strs[0]
        result = ""
        for ele in strs:
            if ele=="":
                return ""
        for i in range(0,len(target)):
                for j in range(1,len(strs)):
                    if i >= len(strs[j]):
                        return result
                    if target[i]==strs[j][i]:
                        pass
                    else:
                        return result
                result = target[:i+1]
        return result
                
        