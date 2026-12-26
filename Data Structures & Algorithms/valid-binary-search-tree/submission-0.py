class Solution:
    def isValidBST(self, root: TreeNode) -> bool:

        def is_valid(node, minn, maxx):

            # If we reach an empty child, that subtree is valid
            if not node:
                return True

            # Check whether this node violates its boundaries
            if node.val <= minn or node.val >= maxx:
                return False

            # Everything on the left must be smaller than this node
            left_valid = is_valid(node.left, minn, node.val)

            # Everything on the right must be greater than this node
            right_valid = is_valid(node.right, node.val, maxx)

            return left_valid and right_valid

        return is_valid(root, float('-inf'), float('inf'))
'''

input:root allows us to go though the whole tree

Goal: Return True is tree is valid false other wise

questions:
what do we return if the tree only has 1 node or no nodes?


possible approach:

if not root:
    return False


    def check_nodes(root):

        #check if its valid 
        if root.left:
            if root.left.val >= root.val:
                return false
        
        if root.right:
            if root.right.val >= root.val:
                return false

        
    
    #now im trying to figure our how im going to travese

    left_child = root.left
    right_child = root.left

    #check for left and right 
    check_nodes(left_child)
    check_nodes(right_child)

    #call the function recruvesiley so it can keep doing that

    return self.goodNodes(root)




'''
        