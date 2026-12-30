# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:
    """
    - can we just do an in order traversal and then move the pointers manually?
    """
    def __init__(self, root: Optional[TreeNode]):
        self.path = []
        self.inorder(root)
        self.cur = 0
        self.end = len(self.path)

    """
    Returns true if there exists a number in the traversal to the right of the pointer, otherwise returns false
    """
    def next(self) -> int:
        res = self.path[self.cur]
        self.cur += 1
        return res
        

    def hasNext(self) -> bool:
        return self.cur < self.end

    def inorder(self, root):
        if not root:
            return
        
        self.inorder(root.left)
        self.path.append(root.val)
        self.inorder(root.right)



# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()