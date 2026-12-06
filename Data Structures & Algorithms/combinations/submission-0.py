class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        def helper(i, curr, comb):
            if len(curr) == k:
                comb.append(curr.copy())
                return

            if i > n:
                return

            curr.append(i)
            helper(i+1, curr, comb)

            curr.pop()

            helper(i+1, curr, comb)
        
        res = []
        helper(1, [], res)

        return res


        