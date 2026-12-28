class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        row = len(grid)
        col = len(grid[0])
        visited = set()
        islands = 0

        def BFS(x, y):
            if x < 0 or x >= row or y < 0 or y >= col or grid[x][y] != "1":
                return
            else:
                grid[x][y] = 0
                BFS(x + 1, y)
                BFS(x, y + 1)
                BFS(x - 1, y)
                BFS(x, y - 1)

        
        for i in range(row):
            for j in range(col):
                if grid[i][j] == "1":
                    islands += 1
                    BFS(i, j)
        
        return islands

        

        