# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        ##have a helper that checks if both nodes are in that subtree
        ##if helper returns true for left subtree, recurse on left subtree
        ## likewise for right
        ##if both false, that means that is a lowest common ancestor, return that number
        def p_helper(p_copy, root) -> bool: ##check if both are in that subtree
            if root is None: ##reached bottom and both not found
                return False
            ##if p is found
            if root.val == p_copy.val:
                print("p found")
                return True
            else: ##both not found
                return p_helper(p_copy, root.left) or p_helper (p_copy, root.right)
        
        def q_helper(q_copy, root) -> bool: ##check if both are in that subtree
            if root is None: ##reached bottom and both not found
                return False
            ##if p is found
            if root.val == q_copy.val:
                print("q found")
                return True
            else: ##both not found
                return q_helper(q_copy, root.left) or q_helper (q_copy, root.right)

        if p_helper(p, root.left) and q_helper(q, root.left): #if both are found in the left
            print("left")
            return self.lowestCommonAncestor(root.left, p, q)
        if p_helper(p, root.right) and q_helper(q, root.right):
            print("right")
            return self.lowestCommonAncestor(root.right, p, q)
        else: ##not found in both left and right
            return root
            

        