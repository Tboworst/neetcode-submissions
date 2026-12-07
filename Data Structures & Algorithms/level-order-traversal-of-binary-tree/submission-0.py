
import collections

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        # Create an array for the final result
        result = []

        # Handle an empty tree
        if not root:
            return result

        # Create a queue and add the root to that queue
        q = collections.deque()
        q.append(root)

        # While the queue has elements
        while q:

            # Get the current length of the queue
            # This represents the number of nodes at this level
            qlen = len(q)

            # Create an array for the current level
            level = []

            # Process only the nodes currently in the queue
            for i in range(qlen):

                # Remove the leftmost node
                node = q.popleft()

                # Add its value to the current level
                level.append(node.val)

                # Add its children to the queue
                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

            # Add the completed level to the final result
            result.append(level)

        return result



'''
Input: root -> leads all the waydown to bottomof tree

Clatifying question: Whatdoes it mean by a nested list

Goal:Return nested list of tree

Questions: What if their is only one level withing the tree
d?

THe level order checks from left to right:

Dont know to check to check level order stuff 

For a level order traversal,ideally FIFO ->queue

'''