"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
import heapq
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0
        meetings = sorted(intervals, key = lambda x:x.start)
        n = len(meetings)
        heap = []
        heapq.heappush(heap,meetings[0].end)

        for i in range(1,n):
            if meetings[i].start>=heap[0]:
                heapq.heappop(heap)
            heapq.heappush(heap,meetings[i].end)
        
        return len(heap)