class Solution:

  def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
    m = len(matrix)
    n = len(matrix[0])

    trans = [[0] * m for _ in range(n)]

    for i in range(m):
      for j in range(n):
        trans[j][i] = matrix[i][j]

    return trans
