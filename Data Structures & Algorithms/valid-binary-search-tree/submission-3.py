# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import math

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        low = -math.inf
        high = math.inf

        def backtracking(root, low, high):

            if root is None:
                return True

            if root.val <= low or root.val >= high:
                return False

            if root.left:
                if not backtracking(root.left, low, root.val):
                    return False

            if root.right:
                if not backtracking(root.right, root.val, high):
                    return False

            return True

        return backtracking(root, low, high)