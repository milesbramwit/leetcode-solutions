# Time complexity: O(n log n), where n is the number of workers

import heapq

class Solution(object):
    def mincostToHireWorkers(self, quality, wage, k):
        """
        :type quality: List[int]
        :type wage: List[int]
        :type k: int
        :rtype: float
        """
        workers = sorted((float(w) / q, q) for q, w in zip(quality, wage))

        heap = []
        total_quality = 0
        ans = float('inf')

        for ratio, q in workers:
            heapq.heappush(heap, -q)
            total_quality += q

            if len(heap) > k:
                total_quality += heapq.heappop(heap)

            if len(heap) == k:
                ans = min(ans, ratio * total_quality)

        return ans
