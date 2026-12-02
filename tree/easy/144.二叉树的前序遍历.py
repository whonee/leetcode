#
# @lc app=leetcode.cn id=144 lang=python3
#
# [144] 二叉树的前序遍历
#

# @lc code=start
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        def f(root: TreeNode | None, ans: list):
            if root is None:
                return
            ans.append(root.val)
            f(root.left, ans)
            f(root.right, ans)

        ans = []
        f(root, ans)
        return ans


# @lc code=end
