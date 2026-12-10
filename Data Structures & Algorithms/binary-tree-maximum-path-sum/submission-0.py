# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# 3 options, either we split at node, or do not split at node, or do not take it
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = [root.val]

        #function that calculates the max path sum without spliting and passing through the node
        def dfs(root):
            if root is None:
                return 0
            
            leftMax = dfs(root.left)
            rightMax = dfs(root.right)
            leftMax = max(leftMax, 0) #include the case where leftmax is 0, so better to exclude it
            rightMax = max(rightMax, 0)

            res[0] = max(res[0], root.val + leftMax + rightMax) 
            return max(root.val + leftMax, root.val + rightMax)
        dfs(root)
        return res[0]
        