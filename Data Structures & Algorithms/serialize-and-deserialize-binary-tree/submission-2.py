# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string. aka preorder and inorder
    # take not that the standard preorder and inorder template requires indexof which restricts duplicate. find a way to enable that
    def serialize(self, root: Optional[TreeNode]) -> str:
        inorder_lst = []
        preorder_lst = []
        serial = [0]
        def dfs(root):
            if root is None:
                return 
            tag = f"{root.val}#{serial[0]}"
            serial[0] += 1

            preorder_lst.append(tag)
            dfs(root.left)
            inorder_lst.append(tag)
            dfs(root.right)
        dfs(root)
        return ",".join(preorder_lst) + "|" + ",".join(inorder_lst)
        
                

        
    # Decodes your encoded data to tree. preorder and inorder algorithm
    def deserialize(self, data: str) -> Optional[TreeNode]:
        preorder_str, inorder_str = data.split("|")
        preorder_lst = preorder_str.split(",")
        inorder_lst = inorder_str.split(",")
        if preorder_lst[0] == "":
            return None

        def tree_builder(preorder_lst, inorder_lst):
            if len(preorder_lst) == 0:
                return None
            root_element = preorder_lst[0] # 1#0
            root = TreeNode(root_element.split("#")[0])
            inorder_index = inorder_lst.index(root_element)
            root.left = tree_builder(preorder_lst[1:1 + inorder_index], inorder_lst[0: inorder_index])
            root.right = tree_builder(preorder_lst[1 + inorder_index::], inorder_lst[inorder_index + 1::])
            return root
        
        return tree_builder(preorder_lst, inorder_lst)



