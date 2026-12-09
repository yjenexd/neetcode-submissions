# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def validBSTHelper(root, hi, lo):
            if root is None:
                return True
            if root.val >= hi or root.val <= lo:
                return False
            if root.val < hi and root.val > lo:
                return validBSTHelper(root.left, root.val, lo) and validBSTHelper(root.right, hi, root.val)
        return validBSTHelper(root, float('inf'), float('-inf'))