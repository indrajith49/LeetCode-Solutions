from typing import List
from collections import defaultdict


class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Step 1: Build the Adjacency List
        # We map each course to a list of courses that depend on it.
        # Example: {0: [1, 2]} means taking 0 unlocks 1 and 2.
        preMap = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            preMap[crs].append(pre)

        # Step 2: Create the visited array
        # 0 = unvisited, 1 = visiting, 2 = visited
        visited = [0] * numCourses

        # Step 3: The DFS function
        def dfs(crs):
            # Base case 1: If we find a cycle (state 1)
            if visited[crs] == 1:
                return False

            # Base case 2: If we already checked this course and it's safe (state 2)
            if visited[crs] == 2:
                return True

            # Mark the current course as "Visiting"
            visited[crs] = 1

            # Check all the prerequisites for this course
            for pre in preMap[crs]:
                if not dfs(pre):  # If any prerequisite creates a cycle...
                    return False  # ...then this course also creates a cycle.

            # If we finished checking all prerequisites without finding a cycle:
            visited[crs] = 2  # Mark as "Visited" (Safe)
            return True

        # Step 4: Check every course
        for crs in range(numCourses):
            if not dfs(crs):
                return False

        return True