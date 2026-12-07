# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        result = []

        if not root:
            # list of integers so return this
            return []
        
        q = collections.deque()
        q.append(root)


        while q:

            #usually levels will be held in this but no need to keep it sunce we are adding straight to result 
            #make sure you get the len of q at the currect time this will allow us to pop acertain amout of time 
            qlen = len(q)
            for i in range(qlen):
                node = q.popleft()
                
                #this is our first value meaning the right most
                if i == 0:
                    result.append(node.val)
                
                #if these are valid, do right first because r -> l approach
                if node.right:
                    q.append(node.right)
                

                #made sure to add this before if the left child has a right child we need that for our tree

                #also helps us to check if theu are valid null we dont want to add that 
                if node.left:
                    q.append(node.left)
                
            
            #check if our current node is valid we want to add the value of that node to result
    
        return result
                


'''
Input:Root-> The binary tree

Goal:
Return a list of integers of the values on the right side of the binary tree
 
Edge case:
What if the binary tree is empty?
What if it does not contain anything on the ride side?

Possible pattern:
BFS we could techinally go my level
from the right side so the first value will be the one of the outer right 
from that it will be a list of levels
we cluld reutn loop through and get the 0th index of each of the = rightmost
we put those values as we go iunto our results list and return that

Corrections as learning:

Things to also pay attention to though?
Though we got the right aswer pay attention to dfact that out soulutions counts left = i = 0 at one point 

becasue if only the left child exitst it  will be added as i = 0 so it assuments in the right node with coudk give an wropng answer if we are only looking at right

- this quesiotns works since it assuemnts that if only one node it has to be visible -. could also be an edge case to ask intetviwer ?

Things that worked here:
When im confused on something like addintg it or deleting it, quesiotn why that would work or not ? its funcitonality wihtin the code basically 

Time: \(O(n)\)	Every node is processed once.
Space: \(O(n)\)	Queue can hold up to \(O(n)\) nodes in the widest level.
Result: \(O(h)\)	One value per level, where \(h\) is tree height.


No need to loop to get the 1st value of each list because we only want oen that wouldbe unnceasry extra space

'''
        