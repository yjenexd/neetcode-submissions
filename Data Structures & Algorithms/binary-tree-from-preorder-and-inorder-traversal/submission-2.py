# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        d = {x: i for i, x in enumerate(inorder)}

        def helper(pre_left: int, pre_right: int, in_left: int, in_right: int) -> Optional[TreeNode]:
            if pre_left > pre_right:
                return None

            val = preorder[pre_left]
            inorder_index = d[val]
            # Number of nodes in the left subtree
            left_size = inorder_index - in_left

            root = TreeNode(val)
            root.left = helper(pre_left + 1, pre_left + left_size, in_left, inorder_index - 1)
            root.right = helper(pre_left + left_size + 1, pre_right, inorder_index + 1, in_right)
            return root

        return helper(0, len(preorder) - 1, 0, len(inorder) - 1)

        
            
        