class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj_list = {}
        for i in range(n):
            adj_list[i] = set()

        for start, end in edges:
            adj_list[start].add(end)
            adj_list[end].add(start)

        visited = set()
        count = 0
        for i in range(n):
            if i not in visited:
                self.dfs(i, adj_list, visited)
                count += 1
        return count
        

    def dfs(self, node, adj_list, visited):
        if node in visited:
            return
        visited.add(node)
        for neighbor in adj_list[node]:
            self.dfs(neighbor, adj_list, visited)

        