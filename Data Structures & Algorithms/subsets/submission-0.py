class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        # where we ould hold the result of the actual subsets
        res = []

        #recruivive function to backtrack
        #holds the current subsets
        path = []

        def backtrack(start):
            #saves the current subset, path[;] <- creates copy of current list,or you can .copy()<- but it would have to be the samlelst
            res.append(path[:])

            #explore all the cbhoice chocies by loop through the list
            # from the corrent value all the way to the end of the list
            for i in range(start,len(nums)):

                #add the the current value to path since its technically a smaller array

                path.append(nums[i])

                #explore call the function to do everything back to this point          
                #explores down and adds
                backtrack(i+1)

                #undo once we get to the end
                path.pop()

        #do this starting from the first value
        backtrack(0)

        return res



'''
Input: nums-> list of n numbers(ranges -10 to 10)

Goal: Return ALL possible options 

Pattern: We are told to return all possible options 
This tells us we need backtracking 



Brute force approach:
maybe nested loops however we would need n loops correct depending on the aount of nums

Example:
nums = [1,2,3]
[[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]] <- all combinations 


Approach: backtracking is basically defs while building a tree

Identy: When do i have a complete answer 
Complete answer when we have the same amount as n 

so if len(subtree path) == len(nums)

Where do I go next?
look through branches until we hae 3 backtrack from the len of the number
pop back add that check if it has any nraches do that again recursively or soemthing 



'''