from collections import deque


class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        q = deque()
        rows, cols = len(mat), len(mat[0])

        for row in range(rows):
            for col in range(cols):
                if mat[row][col] == 0:
                    q.append((row, col))
                else:
                    mat[row][col] = float('inf')

        while q:
            r, c = q.popleft()
            directions = [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]

            for dr, dc in directions:
                if dr < 0 or dr >= rows or dc < 0 or dc >= cols:
                    continue

                if mat[dr][dc] > mat[r][c] + 1:
                    mat[dr][dc] = mat[r][c] + 1
                    q.append((dr, dc))

        return mat