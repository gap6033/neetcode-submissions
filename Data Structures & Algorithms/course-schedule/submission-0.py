class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj_list = {}
        for i in range(numCourses):
            adj_list[i] = set()
        
        for first, second in prerequisites:
            adj_list[first].add(second)

        visited = set()
        for node in adj_list:
            if not self.traverse(node, visited, adj_list):
                return False
        return True
    
    def traverse(self, node, visited, adj_list):
        if node in visited:
            return False
        visited.add(node)
        for _next in adj_list[node]:
            if not self.traverse(_next, visited, adj_list):
                return False
            else:
                adj_list[_next] = set()
        visited.remove(node)
        adj_list[node] = set()
        return True

'''
0:{1}
1:{0}
'''
