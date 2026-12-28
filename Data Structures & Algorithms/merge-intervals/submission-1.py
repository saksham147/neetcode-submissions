class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda i: i[0])

        res = []
        start, end = intervals[0]
        for x, y in intervals:
         
            if start <= x <= end:
                if y > end:
                    end = y

            elif x > end:
                res.append([start, end])
                start = x
                end = y



        res.append([start, end])

        return res
