class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        path = []  # the combination being built

        # put duplicates next to each other so we can skip them
        candidates.sort()

        def backtrack(start, sum_path):
            # BASE CASE 1: found a valid combination
            if sum_path == target:
                result.append(path[:])  # save a copy, since path keeps changing
                return

            # BASE CASE 2: went over, so stop this branch
            if sum_path > target:
                return

            # try each option for the NEXT spot in path
            for i in range(start, len(candidates)):
                # same value already tried for this spot, so skip it
                # (i > start still allows duplicates deeper down, like [1, 1])

                if i > start and candidates[i] == candidates[i - 1]:
                    #move forward since its a duplicate
                    continue

                # CHOOSE
                sum_path += candidates[i]
                path.append(candidates[i])

                # EXPLORE: i + 1 means only use elements after this one
                backtrack(i + 1, sum_path)

                # UNDO, then the loop tries the next option
                sum_path -= candidates[i]
                path.pop()

        backtrack(0, 0)
        return result
    


                

        



'''



Goal:Return all unque combinations of candiaties that sums to target

Edge cases:
Are we guaranteed an answer?
what is the size of candidaties ?
roughly for interview prep

Note: Can return in any combination 

Brute force approach:

Technically do n amount of for loops to get an answer 

if within those:
    sum + i + j +.. equal tototal than we append that as its own list

    result.apped([thoose value])

    This would be exremely inneficient 


Example: candidates = [9,2,2,4,6,1,5] target = 8


Output: [
  [1,2,5], 
  [2,2,4], <- 2 are duplicates so you see it twice
  [2,6]
]


Pattern: Backtracking 
- Told to get all possible combinations 

When do we have a complete asnwer?
- when path(sum) == target


Approach:
res = 


backtracking function:





'''