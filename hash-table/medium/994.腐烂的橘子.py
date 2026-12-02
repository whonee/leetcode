#
# @lc app=leetcode.cn id=994 lang=python3
#
# [994] 腐烂的橘子
#

# @lc code=start
from collections import deque


class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        q = deque()
        cnt = 0
        cnt1 = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    q.append((i, j))
                if grid[i][j] == 1:
                    cnt1 += 1

        if not q and cnt1 == 0:
            return 0

        direction = [(0, -1), (0, 1), (-1, 0), (1, 0)]
        while q and cnt1:
            for _ in range(len(q)):
                i, j = q.popleft()
                for dx, dy in direction:
                    nxt_i = i + dx
                    nxt_j = j + dy

                    if nxt_i < 0 or nxt_i == m or nxt_j < 0 or nxt_j >= n:
                        continue

                    if grid[nxt_i][nxt_j] == 2 or grid[nxt_i][nxt_j] == 0:
                        continue

                    grid[nxt_i][nxt_j] = 2
                    q.append((nxt_i, nxt_j))
                    cnt1 -= 1
            cnt += 1

        return -1 if cnt1 else cnt


# @lc code=end
