# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

"""
Problem
- LCA but we don't have the binary search tree luxury...
- We have to find the deepest node where each node p and q belong to that subtree

- The root will always be an ancestor. At what point does a node stop becoming an ancestor? 
    - In example 1, 5 will always be an ancestor
    - Going left, right then one of the two won't be an ancestor anymore. 
- if we run into a node == p or q, then we can return that node itself

- Maybe the best way to do this is to first find both p and q 
- [5, 3]
- [5, 3, 1, 12]

- [5, 3, 1, 10]
- [5, 3, 2, 11]

- [5, 4, 9]
- [5, 3, 2, 11]

- ok so if we get a direct path to each p and q, then the last occurence of matching nodes is itself the lowest common ancestor

Time Complexity is 
- O(n) to find p and q, then iterating thru the paths are both O(log(n))
- Space is the same since we're holding onto the path 
"""

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        p_path, q_path = [], []
        self.findNode(root, p, p_path)
        self.findNode(root, q, q_path)

        lca = None
        # now we have to find the last occurrence
        # can do shorter of the two cause the ancestor is guaranteed to be found
        # at or before that
        # also guarantees the root will be included, so lca will never be none
        for i in range(min(len(p_path), len(q_path))):
            if p_path[i].val == q_path[i].val:
                lca = p_path[i]
            else:
                break

        return lca


    def findNode(self, root, node, path):
        if not root:
            return False
        
        if root.val == node.val:
            path.append(root)
            return True

        path.append(root)
        if self.findNode(root.left, node, path):
            return True
        
        if self.findNode(root.right, node, path):
            return True
        path.pop()

        return False

"""
[5, 3, 1]
"""

        