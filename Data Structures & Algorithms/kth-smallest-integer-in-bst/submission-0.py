# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from functools import cache
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        #it is either in the left subtree, the root itself or in the right subtree. Need a counter function 
        @cache
        def count_node(root):
            if root is None:
                return 0
            return 1 + count_node(root.left) + count_node(root.right)
        
        if k <= count_node(root.left):
            return self.kthSmallest(root.left, k)
        elif k == count_node(root.left) + 1:
            return root.val
        else:
            return self.kthSmallest(root.right, k - (count_node(root.left) + 1))
        