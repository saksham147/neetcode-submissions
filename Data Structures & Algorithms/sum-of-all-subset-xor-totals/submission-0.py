class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        def helper(i, currSet, subSet):
            if i >= len(nums):
                subSet.append(currSet.copy())
                return

            currSet.append(nums[i])
            helper(i+1, currSet, subSet)
            currSet.pop()

            helper(i+1, currSet, subSet)


        
        sub = []
        curr = []

        helper(0, sub, curr)
        res = 0
        for i in curr:
            r = 0
            for j in i:
                r = r ^ j
            res = res + r
        return res
