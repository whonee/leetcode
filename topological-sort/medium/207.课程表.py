#
# @lc app=leetcode.cn id=207 lang=python3
#
# [207] 课程表
#

# @lc code=start
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        indegree = [0] * numCourses
        graph = [[] for _ in range(numCourses)]

        for line in prerequisites:
            indegree[line[0]] += 1
            graph[line[1]].append(line[0])

        stack = []

        for i in range(numCourses):
            if indegree[i] == 0:
                stack.append(i)
        while stack:
            idx = stack.pop()
            for j in graph[idx]:
                indegree[j] -= 1
                if indegree[j] == 0:
                    stack.append(j)

        return not any(indegree)


# @lc code=end


if __name__ == "__main__":
    res = Solution().canFinish(3, [[1, 0], [0, 1]])
    print(res)
