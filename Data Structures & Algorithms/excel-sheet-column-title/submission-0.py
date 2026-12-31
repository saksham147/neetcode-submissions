class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        def colToTitle(col):
            if col == 0:
                return ""

            n = col - 1
            return colToTitle(n // 26) + chr(n % 26 + ord('A'))

        
        return colToTitle(columnNumber)