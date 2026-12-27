class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        trips.sort(key=lambda t: t[1])

        minHeap = []
        curPass = 0

        for trip in trips:
            num = trip[0]
            start = trip[1]
            end = trip[2]
            while minHeap and minHeap[0][0] <= start:
                curPass -= heapq.heappop(minHeap)[1]

            curPass += num
            if curPass > capacity:
                return False

            heapq.heappush(minHeap, [end, num])

        return True