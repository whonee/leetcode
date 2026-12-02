#
# @lc app=leetcode.cn id=102 lang=python3
#
# [102] 二叉树的层序遍历
#

# @lc code=start
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        return str(self.val)


class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        ans = []
        if root is None:
            return ans

        q1, q2 = [], []
        q1.append(root)
        while q1:
            tmp = []
            q1, q2 = q2, q1
            while q2:
                node: TreeNode = q2.pop(0)
                tmp.append(node.val)
                if node.left:
                    q1.append(node.left)
                if node.right:
                    q1.append(node.right)
            ans.append(tmp)
        return ans


# @lc code=end

if __name__ == "__main__":
    root = TreeNode(3)
    root.left = TreeNode(9)
    root.right = TreeNode(20)
    root.left.left = TreeNode(1)
    root.left.right = TreeNode(2)
    root.right.left = TreeNode(15)
    root.right.right = TreeNode(7)

    ans = Solution().levelOrder(root)
    print(ans)
