class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        m = len(matrix)
        n = len(matrix[0])
        places = list()
        for i in range(m):
            for j in range(n):
                if matrix[i][j]==0:
                    places.append([i,j])
        
        for i in range(len(places)):
            for j in range(n):
                matrix[places[i][0]][j] = 0
        
        for i in range(len(places)):
            for j in range(m):
                matrix[j][places[i][1]] = 0
        

        