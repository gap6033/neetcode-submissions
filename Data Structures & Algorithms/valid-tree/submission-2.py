from collections import deque

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        
        adj_list = {}
        for i in range(n):
            adj_list[i] = set()

        for start, end in edges:
            adj_list[start].add(end)
            adj_list[end].add(start)

        visited = set()
        self.dfs(0, adj_list, visited)
        if len(visited) != n:
            return False
        return True

    def dfs(self, node, adj_list, visited):
        if node in visited:
            return
        visited.add(node)
        for neighbor in adj_list[node]:
            self.dfs(neighbor, adj_list, visited)

        