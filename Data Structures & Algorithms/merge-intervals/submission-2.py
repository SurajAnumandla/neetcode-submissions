class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals:
            return intervals
        meetings = sorted(intervals, key = lambda x:x[0])
        ans = [meetings[0]]
        n = len(meetings)
        for i in range(1,n):
            start,end = meetings[i]
            if start <= ans[-1][1]:
                ans[-1][1] = max(end, ans[-1][1])
            else:
                ans.append([start,end])
        return ans