class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        if not intervals:
            return 0
        schedules = sorted(intervals,key = lambda x:x[0])
        ans = [schedules[0]]
        count = 0
        n = len(schedules)
        for i in range(1,n):
            if schedules[i][0]< ans[-1][1]:
                count+=1
                ans[-1][1] = min(ans[-1][1],schedules[i][1])
            else:
                ans.append(schedules[i])
        return count
