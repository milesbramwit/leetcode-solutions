# Time complexity: O(f log f + p log p), where f is flowers and p is people

class Solution(object):
    def fullBloomFlowers(self, flowers, people):
        """
        :type flowers: List[List[int]]
        :type people: List[int]
        :rtype: List[int]
        """
        total_flowers = len(flowers)

        starts = sorted(start for start, end in flowers)
        ends = sorted(end for start, end in flowers)

        hashmap = {}
        start_index = end_index = 0

        for arrival_time in sorted(people):

            while start_index < total_flowers and starts[start_index] <= arrival_time:
                start_index += 1

            while end_index < total_flowers and ends[end_index] < arrival_time:
                end_index += 1

            hashmap[arrival_time] = start_index - end_index

        return [hashmap[person] for person in people]
