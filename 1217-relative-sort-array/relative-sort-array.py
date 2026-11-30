class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        j = 0
        for ele in arr2:
            for i in range(j,len(arr1)):
                if ele == arr1[i]:
                    arr1[i],arr1[j] = arr1[j],arr1[i]
                    j+=1
        
        for i in range(j,len(arr1)-1):
            for k in range(j,len(arr1)-1):
                if arr1[k] > arr1[k+1]:
                    arr1[k],arr1[k+1] = arr1[k+1],arr1[k]
        
        return arr1
                
        
        