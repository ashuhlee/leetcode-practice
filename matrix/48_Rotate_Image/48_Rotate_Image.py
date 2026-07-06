class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        n = len(matrix)

        # transpose
        for i in range(n):  # i = which row
            for j in range(i + 1, n):
                # j = which column, starting AFTER the diagonal
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        for row in matrix:
            row.reverse()