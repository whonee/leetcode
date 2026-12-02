#
# @lc app=leetcode.cn id=547 lang=python3
#
# [547] 省份数量
#

# @lc code=start
class UF:
    def __init__(self, n: int) -> None:
        self.parent = [_ for _ in range(n)]
        self.cnt = n

    def find(self, x: int) -> int:
        if x == self.parent[x]:
            return x
        p_root = self.find(self.parent[x])
        self.parent[x] = p_root
        return p_root

    def union(self, x: int, y: int) -> None:
        x_root = self.find(x)
        y_root = self.find(y)
        if x_root != y_root:
            self.parent[x_root] = y_root
            self.cnt -= 1


class Solution:
    def findCircleNum(self, isConnected: list[list[int]]) -> int:
        n = len(isConnected)
        uf = UF(n)
        for i in range(n):
            for j in range(i + 1, n):
                if isConnected[i][j] == 1:
                    uf.union(i, j)
        return uf.cnt


# @lc code=end
