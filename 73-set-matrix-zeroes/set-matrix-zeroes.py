
class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        row=len(matrix)
        col=len(matrix[0])

        rt=[0 for _ in range(row)]
        ct=[0 for _ in range(col)]

        for i in range(row):
            for j in range(col):
                if matrix[i][j]==0:
                    rt[i]=1
                    ct[j]=1

        for i in range(row):
            for j in range(col):
                if rt[i]==1 or ct[j]==1:
                    matrix[i][j]=0

        return matrix
