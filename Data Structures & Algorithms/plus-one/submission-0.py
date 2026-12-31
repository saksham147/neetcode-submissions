class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:

        length = len(digits) - 1
        num = 1
        for i in digits:
            num = num + ((10 ** length)* i)
            length = length - 1



        res = list(map(lambda x: int(x), list(str(num))))
        return(res)