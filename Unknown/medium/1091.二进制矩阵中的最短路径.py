#
# @lc app=leetcode.cn id=1091 lang=python3
#
# [1091] 二进制矩阵中的最短路径
#

# @lc code=start
from collections import deque


class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        n = len(grid)

        if grid[0][0] != 0 or grid[n - 1][n - 1] != 0:
            return -1

        if n == 1:
            return 1

        cnt = 1
        d = [(-1, -1), (-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1)]
        q = deque()
        q.append((0, 0))
        over = False
        while q and not over:
            for _ in range(len(q)):
                x, y = q.popleft()
                if grid[x][y] == 1:
                    continue
                grid[x][y] = 1
                for dx, dy in d:
                    nxt_x, nxt_y = x + dx, y + dy
                    if nxt_x == nxt_y and nxt_x == n - 1:
                        grid[nxt_x][nxt_y] = 1
                        over = True
                        break

                    if nxt_x < 0 or nxt_y < 0 or nxt_x >= n or nxt_y >= n:
                        continue

                    if grid[nxt_x][nxt_y] == 1:
                        continue

                    q.append((nxt_x, nxt_y))

                if over:
                    break
            cnt += 1
            if over:
                break
        return -1 if grid[n - 1][n - 1] == 0 else cnt


# @lc code=end

if __name__ == "__main__":
    print(Solution().shortestPathBinaryMatrix([[0, 0, 0], [1, 1, 0], [1, 1, 0]]))
