class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:

        if len(intervals) == 0:
            return 0

        intervals.sort(key = lambda x: x[1])
        num_intervals = 1
        start = intervals[0][0]
        end = intervals[0][1]
        
        for i in range(1,len(intervals)):

            if intervals[i][0] >= end:
                num_intervals += 1
                end = intervals[i][1]
            else:
                continue

        return len(intervals) - num_intervals