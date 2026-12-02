#
# @lc app=leetcode.cn id=236 lang=python3
#
# [236] 二叉树的最近公共祖先
#

# @lc code=start
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


class Solution:
    def lowestCommonAncestor(
        self, root: "TreeNode | None", p: "TreeNode", q: "TreeNode"
    ) -> "TreeNode | None":

        # def dfs(node: TreeNode | None, p, q) -> tuple[bool, bool, TreeNode | None]:
        #     if node is None:
        #         return False, False, None
        #     l_has_p, l_has_q, l_ans = dfs(node.left, p, q)

        #     if l_ans:
        #         return True, True, l_ans

        #     r_has_p, r_has_q, r_ans = dfs(node.right, p, q)

        #     if r_ans:
        #         return True, True, r_ans

        #     has_p = l_has_p or r_has_p or node.val == p.val
        #     has_q = l_has_q or r_has_q or node.val == q.val

        #     ans = node if has_p and has_q else None
        #     return has_p, has_q, ans

        # return dfs(root, p, q)[-1]

        if not root or root.val == p.val or root.val == q.val:
            return root

        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)
        if left and right:
            return root
        return left or right


# @lc code=end
