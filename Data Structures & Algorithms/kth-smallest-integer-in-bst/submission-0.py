# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        # this is the values that will be
        values = []

        def inorder(node):
            if not node:
                return

            inorder(node.left)# finish everything on the left

            values.append(node.val)  #append current node

            inorder(node.right)#finish everything on the right

            #print the valu


        inorder(root)
        
        # return the kth indexed value 
        return values[k-1]








'''
Input:
root allows us to go through the whole tree
K-> the kth smallest value we are looking for 


Goal: Return thekth samllest value in the tree

Questions: what happens when we have only root?
what happens if the BST does not satisfies or is it guaranteed to satisfy BST


brute force:
just go through the tree recruvsively can use an helper funciton
get to the bottom of the tree, adding each value to an lsit of int
python sort function O (log n )time

return list[k-1]

possible approach:

a min heap of size k and the min and max pattern to check 



'''
        