
import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:


        #make the values in the stones negative before heap
        for stone in range(len(stones)):
            stones[stone] = -stones[stone]

        #create the heap out of our values
        heapq.heapify(stones)


        while len(stones) > 1:
            # x is the smaller of the 2 values and y largest
            #negate the value so they can come back positive 
            y = -heapq.heappop(stones)
            x = -heapq.heappop(stones)

            if x == y:
                #countinue becasue they were already from the heap
                continue 
                #can x ever be less than y, make it positive jsut to check 
            
            if x <y:
            #substract abs value of both if not we weill get lower
                substracted = y - x
                #make it negative and put it back 
                heapq.heappush(stones,-substracted)
            
            #return make sure its negated so it comes back positiv
        
        #after our collisions make sure stones as something
        if stones:
            return -stones[0]
        
        # this means we did not find anuthing 

        return 0

    
# Time complexity: building heap O(n) + pop/push O(log n),O(n) negating = O(n log n) 
# O(n) - space
        


'''


Optimal Approach:
Max heap - 
    - keeps top values at the top 
    - y is stones[0] and x stones[1]
    - if equal call heappop twice
    -if x < y, substack x - y keep value in heap

    Do we do this while heap still contains element or do we just keep doing it ?



Input: Stone an list of integers representing the weight of stones
stone[i] <-weight of that stone

Goal: Return the weight of the last remaning stone

Quesitons: Are we guaranteed to find an answer, what if we dont have any stones remaning?
When keeping the weight if x < y do we keep in withing the array in a sorted manner?

Keep in mind: if stones are same weight destroy both, so remove from array 


if x < y, keep the weight y - x within array 

Example:
stones = [2,3,6,2,4]

stones= 6,4,3,2,2

x has to be the smallest of the 2 values

6-4 = 2

[2,3,2,2]
3-2

[1,2,2]

2-2 = 1

[1] <- last value within the array 

return stones[i]

reorder so we have the 2 heaviest weights at the front 


Brute force approach:

Array sorted

take the x will equal min of both values

if x and y equal to each other 
call remove from the front array the array twice 

if x < y = x-y leaving the value inside
and we sort again stones.sort(reverse=True)

return the last value 

Time: O(nlogn) + O(n) for addding back inside the array -. O(n^2 log n )

'''