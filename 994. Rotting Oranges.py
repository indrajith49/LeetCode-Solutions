from collections import deque
from typing import List


class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque()
        time, fresh = 0, 0
        rows, cols = len(grid), len(grid[0])

        #Count fresh oranges and add all rotten ones to the queue
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    q.append([r, c])

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        #BFS (Layer by layer)
        while q and fresh > 0:
            for _ in range(len(q)):
                r, c = q.popleft()

                for dr, dc in directions:
                    row, col = dr + r, dc + c

                    if (row < 0 or row >= rows or col < 0 or col >= cols or grid[row][col] != 1):
                        continue

                    grid[row][col] = 2
                    q.append([row, col])
                    fresh -= 1
            time += 1

        #Check if all oranges are rotten
        return time if fresh == 0 else -1