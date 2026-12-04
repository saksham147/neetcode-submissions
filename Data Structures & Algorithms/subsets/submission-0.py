class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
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
        return curr
