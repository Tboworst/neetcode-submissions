import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        #create a heap that will hold our values
        heap = []
        heapq.heapify(heap)

        #loop throght the points and calcualte their ditance

        for x,y in points:
            distance = x*x + y*y
            # now that we have distance add those points into the heap
            #paired with the original points
            heapq.heappush(heap,(distance,[x,y]))


        #all points added now we go though range k and pop k times

        #result to hold our results for ones we popped
        result = []
        for _ in range(k):
            
            #unpack points and distance by setting it to pop
            distance, point =heapq.heappop(heap)

            result.append(point)

        #exactly k times
        return result
            



'''
input: points -> an array with 2 pairs each representing x and y of the at i 

Goal: Return the k closest points to the origin 

Question: Is the origin always the same? is it always (0,0) ?
We will always have an answer ?


Example: points = [[0,2],[2,2]], k = 1

we are returning only once of the closest points 

0,2 will be the closest because of the equation we 


return only [0,2] k = 1

Brute-force possibly 
Pattern:
It's asking us to return the k cloest points, need a dsa that takes smallest or largest

Min-heap 

Approach:

Does a min-heap naturally know the size difference ?

Possible approach?

create a min-heap of size k 

from the array we currently have
-not repeadtly moving elements

'''
        