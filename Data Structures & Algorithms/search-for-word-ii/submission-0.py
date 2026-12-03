
class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.word = -1

    def insert(self, word: str, index: int) -> None:
        curr = self
        for char in word:
            char_index = ord(char) - ord('a')
            if self.children[char_index] is None:
                self.children[char_index] = TrieNode()
            self = self.children[char_index]
        self.word = index


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        def dfs(node, row, col):
            char = ord(board[row][col]) - ord('a')

            if node.children[char] is None:
                return

            node = node.children[char]

            if node.word >= 0:
                result.append(words[node.word])
                node.word = -1

            original_char = board[row][col]
            board[row][col] = '#'

            directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
            for r, c in directions:
                new_row, new_col = row + r, col + c
                if (0 <= new_row < rows and
                    0 <= new_col < cols and
                    board[new_row][new_col] != '#'):
                    dfs(node, new_row, new_col)

            board[row][col] = original_char

        trie_root = TrieNode()
        for index, word in enumerate(words):
            trie_root.insert(word, index)

        rows, cols = len(board), len(board[0])
        result = []

        for row in range(rows):
            for col in range(cols):
                dfs(trie_root, row, col)

        return result
