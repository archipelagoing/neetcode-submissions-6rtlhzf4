class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        matrix.reverse()
        # Reverse the matrix vertically
        # matrix.reverse()

        # 1 2 3  7 8 9.        needs to be    741
        # 4 5 6  4 5 6                        852
        # 7 8 9. 1 2 3.                       963
        # Transpose the matrix
        for i in range(len(matrix)):
            for j in range(i + 1, len(matrix)):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        