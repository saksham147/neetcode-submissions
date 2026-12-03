"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        def dfs(num, row, col):
            allSame = True
            for i in range(num):
                for j in range(num):
                    if grid[row][col] != grid[row + i][col + j]:
                        allSame = False
                        break
            if allSame:
                return Node(grid[row][col], True)

            num = num // 2
            topleft = dfs(num, row, col)
            topright = dfs(num, row, col + num)
            bottomleft = dfs(num, row + num, col)
            bottomright = dfs(num, row + num, col + num)

            return Node(0, False, topleft, topright, bottomleft, bottomright)

        return dfs(len(grid),0,0)