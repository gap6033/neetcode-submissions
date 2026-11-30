from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        treasure_chests = deque()
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 0:
                    treasure_chests.append((r, c, 0))

        while treasure_chests:
            r, c, dist = treasure_chests.popleft()
            neighbors = [(0,1), (1,0), (0,-1), (-1,0)]
            for row, col in neighbors:
                new_r, new_c = r + row, col + c
                if new_r < 0 or new_c < 0 or new_r == len(grid) or new_c == len(grid[0]):
                    continue
                if grid[new_r][new_c] == -1:
                    continue
                if grid[new_r][new_c] == 0:
                    continue
                if grid[new_r][new_c] > dist + 1:
                    grid[new_r][new_c] = dist + 1
                    treasure_chests.append((new_r, new_c, dist + 1))

        
                
