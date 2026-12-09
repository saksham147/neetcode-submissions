class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        total_length = sum(nums)
        if total_length % k != 0:
            return False

        length = total_length // k
        res = [0] * k
        nums.sort(reverse=True)

        def dfs(i):
            if i == len(nums):
                return True

            for subset in range(k):
                if res[subset] + nums[i] <= length:
                    res[subset] += nums[i]
                    if dfs(i + 1):
                        return True
                    res[subset] -= nums[i]

                if res[subset] == 0:
                    break

            return False

        return dfs(0)