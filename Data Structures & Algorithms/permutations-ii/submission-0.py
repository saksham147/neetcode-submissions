class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = []
        perms = []
        count = {n:0 for n in nums}
        for n in nums:
            count[n] += 1

        def helper():
            if len(perms) == len(nums):
                res.append(perms.copy())
                return

            for i in count:
                if count[i] > 0:
                    perms.append(i)
                    count[i] -= 1

                    helper()
                    count[i] += 1
                    perms.pop()

        helper()
        return res