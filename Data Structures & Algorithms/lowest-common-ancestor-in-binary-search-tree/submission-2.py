
class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        curr = root

        while curr:

            # Both nodes are greater, so move right
            if p.val > curr.val and q.val > curr.val:
                curr = curr.right

            # Both nodes are smaller, so move left
            elif p.val < curr.val and q.val < curr.val:
                curr = curr.left

            # Nodes split sides OR one node is curr
            # Therefore, curr is the lowest common ancestor
            else:
                return curr

        