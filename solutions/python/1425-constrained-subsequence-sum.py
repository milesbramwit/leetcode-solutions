# Time complexity: O(n)

from collections import deque

class Solution(object):
    def constrainedSubsetSum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        dp = nums[:]
        queue = deque()

        for i in range(n):

            while queue and queue[0] < i - k:
                queue.popleft()

            if queue:
                dp[i] += max(0, dp[queue[0]])

            while queue and dp[queue[-1]] <= dp[i]:
                queue.pop()

            queue.append(i)

        return max(dp)
