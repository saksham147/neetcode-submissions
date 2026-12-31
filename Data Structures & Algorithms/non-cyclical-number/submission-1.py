class Solution:
    def isHappy(self, n: int) -> bool:
        def sumOfSquares(num):
            output = 0

            while num:
                digit = num % 10
                digit = digit ** 2
                output += digit
                num = num // 10
            return output
        
        
        
        
        
        slow, fast = n, sumOfSquares(n)
        power = lam = 1

        while slow != fast:
            if power == lam:
                slow = fast
                power *= 2
                lam = 0
            fast = sumOfSquares(fast)
            lam += 1
        return True if fast == 1 else False

    