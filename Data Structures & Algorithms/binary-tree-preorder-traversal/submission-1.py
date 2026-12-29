# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

"""
Iterative...
- preorder you typically visit the node, then you go left then you go right...
- use a stack to remember the visit order
- in typical recursion you visit the first node, then push another frame on top for 2, then you visit 2, and push another frame 4 on. visit 4 then push two Nones on the frame, pop back to 2 and then go left to add 2 to the stack
- if we were to use a stack then we'd have to push them on opposite order?
    - visit 1, then push right and left children on
    - visit 2, then push left and right children on
    - visit 4, no children to push
    - visit 5, no children to push
    - visit 3, push right and left children
    - visit 6, two nones
    - visit 7, two nones

Example
- 
"""
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        stack, res = [], []

        if not root:
            return res

        stack.append(root)
        while stack:
            node = stack.pop()
            res.append(node.val)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)

        return res

        
        