# Time complexity: O(n log n + k log n), where n is the number of projects

import heapq

class Solution(object):
    def findMaximizedCapital(self, k, w, profits, capital):
        """
        :type k: int
        :type w: int
        :type profits: List[int]
        :type capital: List[int]
        :rtype: int
        """

        projects = sorted(zip(capital, profits))
        n = len(projects)
        heap = []
        i = 0

        for _ in range(k):
            while i < n and projects[i][0] <= w:
                heapq.heappush(heap, -projects[i][1])
                i += 1

            if not heap:
                break

            w -= heapq.heappop(heap)

        return w
