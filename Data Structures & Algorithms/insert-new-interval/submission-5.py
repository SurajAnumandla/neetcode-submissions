class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        if not intervals and newInterval:
            return [newInterval]
        intervals.append(newInterval)
        new = sorted(intervals, key = lambda x:x[0])
        n = len(new)
        ans = [new[0]]
        for i in range(1,n):
            start,end = new[i]
            if start<=ans[-1][1]:
                ans[-1][1] = max(ans[-1][1],end)
            else:
                ans.append([start,end])
        return ans