import heapq

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj_list = {}
        for i in range(1, n + 1):
            adj_list[i] = set()

        for u, v, t in times:
            adj_list[u].add((v, t))

        visited = set()
        min_heap = [(0, k)]
        while min_heap:
            curr_t, curr_node = heapq.heappop(min_heap)
            if curr_node not in visited:
                visited.add(curr_node)
                latest_t = curr_t
                for neighbor, t in adj_list[curr_node]:
                    new_t = curr_t + t
                    heapq.heappush(min_heap, (new_t, neighbor))
        
        if len(visited) != n:
            return -1
        
        return latest_t

                
                

        
