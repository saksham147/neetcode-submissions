class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:


        # heapq.heapify(nums)
        h = []
        for value in nums:
            heapq.heappush(h, value)
        arr = [heapq.heappop(h) for i in range(len(h))]

        return arr[-k]

