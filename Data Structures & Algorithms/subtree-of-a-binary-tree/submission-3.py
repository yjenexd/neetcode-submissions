# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def subTreeChecker(check_root: Optional[TreeNode], check_subroot: Optional[TreeNode]):
            if check_root is None and check_subroot is not None:
                return False
            if check_root is not None and check_subroot is None:
                return False
            if check_root is None and check_subroot is None:
                return True
            if check_root.val != check_subroot.val:
                return False  
            return subTreeChecker(check_root.left, check_subroot.left) and subTreeChecker(check_root.right, check_subroot.right)

        if subRoot is None: #if subTree is None, we automatically return True
            return True
        if root is None: #we have reached the bottom of the tree and no match
            return False
        
        if subTreeChecker(root, subRoot):
            return True
        else:
            return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)


        