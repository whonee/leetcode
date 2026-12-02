#
# @lc app=leetcode.cn id=79 lang=python3
#
# [79] 单词搜索
#

# @lc code=start


from collections import Counter


class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        m = len(board[0])
        n = len(board)
        co = Counter()
        cw = Counter(word)
        for l in board:
            co.update(l)
        diff = cw - co
        if diff.most_common():
            return False
        if cw[word[0]] > cw[word[-1]]:
            word = word[::-1]

        def backtrack(i, j, idx):
            if idx == len(word):
                return True

            if i < 0 or i >= n or j < 0 or j >= m:
                return False

            if board[i][j] == "#":
                return False

            if board[i][j] != word[idx]:
                return False

            board[i][j] = "#"
            sub_result = any([
                backtrack(i - 1, j, idx + 1),
                backtrack(i + 1, j, idx + 1),
                backtrack(i, j - 1, idx + 1),
                backtrack(i, j + 1, idx + 1),
            ])
            board[i][j] = word[idx]
            return sub_result

        for i in range(n):
            for j in range(m):
                if board[i][j] == word[0] and backtrack(i, j, 0):
                    return True

        return False


# @lc code=end
