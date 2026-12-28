from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        q = deque()
        mins = 0
        fresh = 0

        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        # Add all rotten oranges to the queue
        # Count all fresh oranges
        for i in range(rows):
            for j in range(cols):

                if grid[i][j] == 2:
                    q.append((i, j))

                elif grid[i][j] == 1:
                    fresh += 1

        # Multi-source BFS
        while q and fresh > 0:

            for i in range(len(q)):

                row, col = q.popleft()

                for dx, dy in directions:
                    newRow = row + dx
                    newCol = col + dy

                    if (0 <= newRow < rows and
                        0 <= newCol < cols and
                        grid[newRow][newCol] == 1):

                        grid[newRow][newCol] = 2
                        fresh -= 1

                        q.append((newRow, newCol))

            mins += 1

        if fresh > 0:
            return -1
        else:
            return mins