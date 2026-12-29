# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

"""
Problem
- zigzag level order is
    - left to right for one level
    - right to left for the next level
- so in normal level order traversal we use a q and
    - add a node, then we add left and right children to q
    - the q would process them in the order it comes in
- what if we used a deque, each level flips between treating it as a stack and q
Example [1], [3, 2], [4, 5, 6, 7], [1, 2, 3, 4]
- visit 1, add in 3 and 2 [3, 2]
- visit 3, add in right and left children [7, 6]
- visit 2, add in right and left children [5, 4]
- visit 4, add in left and right children [1]
- visit 5, add in left and right children [2]
- visit 6, add in left and right children [3,4]
- [1, 2, 3, 4]
- need to then visit 4, 3, 2 ,1 while adding in right and left children


- so first is a stack, we add the r and l children [1]
- second is a stack, we add the l and r children [3, 2]
- third is a stack, we add the r and l children [7, 6, 5, 4]
- fourth is a stack, we add the l and r children [1, 2, 3, 4]
- fith is a stack, we add the r and l children [....]

ok so we can use 2 stacks then and go until both of them are empty
load up the first stack with the root [1]

- if the first stack has elements 
    - go thru each of the nodes and add left and right children to the sec stack
- if the second stack has elements
    - add right and left children to the first stack


"""
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        s1, s2 = [], []
        res = []
        if not root:
            return res

        s1.append(root)

        while s1 or s2:
            if s1:
                level = []
                for _ in range(len(s1)):
                    node = s1.pop()
                    level.append(node.val)

                    if node.left:
                        s2.append(node.left)
                    if node.right:
                        s2.append(node.right)

                res.append(level)
            else:
                level = []
                for _ in range(len(s2)):
                    node = s2.pop()
                    level.append(node.val)

                    if node.right:
                        s1.append(node.right)
                    if node.left:
                        s1.append(node.left)
                        
                res.append(level)

        return res


        
        