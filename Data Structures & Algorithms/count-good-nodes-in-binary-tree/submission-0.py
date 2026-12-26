# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        if not root:
            return 0

        count = 1

        # Store pairs: (node, maximum value along its path)
        queue = deque([(root, root.val)])

        while queue:

            node, max_value = queue.popleft()

            # Check the left child
            if node.left:
                if node.left.val >= max_value:
                    count += 1

                new_max = max(max_value, node.left.val)
                queue.append((node.left, new_max))

            # Check the right child
            if node.right:
                if node.right.val >= max_value:
                    count += 1

                new_max = max(max_value, node.right.val)
                queue.append((node.right, new_max))

        return count
 

'''
Input: Root: Allows us to go through. the whole tree

Goal:Return the amount of nodes that are good(no nodes value greater than x)

Questio: What is node x ?

Time complexity: O(k) <- for each nodes

To think about: The maximum must be for each path specifically 

Possible approach:

Need to hold the maximum value 

can you use bfs to check all the values we encountered so far

set maximum to root first since that the only value 

check both side recursively 

do bfs check the value before we add it to the queue 

is that value greater than max_value:
    if so max_value will equal that value 
    count +=1

    do this till we get to the end of the tree

    return count 


    can pop the values or add ass a pair:
    queue = deque([(node, state)])

'''
        