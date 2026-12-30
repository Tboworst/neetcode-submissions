
class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        # holds all the results
        result = []

        # holds what we see in the current backtracking path
        path = []

        # takes in the starting value and total
        # total holds the current sum of the values in path
        # we pass these into the function so each recursive call
        # knows where to start and what the current sum is
        def backtrack(start, total):

            # if our current sum equals the target, we found a valid combination
            if total == target:

                # appends a COPY of the current path to our results
                # we use [:] so future changes to path don't change this result
                result.append(path[:])

                # return because we already found a valid combination
                # no need to continue exploring this particular path
                return

            # if our current sum exceeds the target, this path is invalid
            if total > target:
                return

            # loop through nums starting at our start index
            # this prevents us from going backward and creating duplicate combinations
            for i in range(start, len(nums)):

                # add the current value to our path
                path.append(nums[i])

                # add the current number to our running sum
                total += nums[i]

                # call the function on the current path and i value
                # we pass i instead of i + 1 because we can reuse the same number
                backtrack(i, total)

                # BACKTRACK:
                # undo the sum we just added
                total -= nums[i]

                # remove the last number we added to the path
                # this lets us explore a different combination
                path.pop()

        # call backtrack starting at index 0 with a total of 0
        backtrack(0, 0)

        # return all valid combinations
        return result



    


'''
Input: nums a list of integers value

Target -> the number we are trying to get to 


Pattern: We can choose the same number an unlimted amount of times
This hints that we are looking at a backtracking problem

Edge cases:
What happens if nums is empty and can it be empty?
what is the possible size of n ?
Are we guarnateed an answer ?

Same if the frequncy of the chose numbers is the same


Example: nums = [2,5,6,9]

target = 9

[9],[2,2,5]

Psuedo code:
- list to hold result

- a list that holds current path 

    helper function for backtracking 

    

    #call the backtracking on the first value

    we call it on the ont the values do the whole backtrack function 

    however how do we do it till get 6 

    if sum == 6:
        result.append(path[:])

        now we call backtralc but for each value we add to the path sum += the values adding to the path 






'''
        