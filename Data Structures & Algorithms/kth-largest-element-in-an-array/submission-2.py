import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        
        min_heap = []
        heapq.heapify(min_heap)

        for num in nums:
            heapq.heappush(min_heap,num)

            if len(min_heap) > k:
                heapq.heappop(min_heap)

        
        return min_heap[0]


'''

TIme complexity:
build heap: O(n) + pop: O(n log n) = O(n log n)
Space: O(1)
Input:
Nums list of unsorted values from -1000 <= nums[i] <= 1000

Goal: Return the kth largest element in the order 

Question: is the list sorted ?
are we guaranteed an answer?


Example:

nums = [2,3,1,1,5,5,4], k = 3

5,5,4,3,2,1,1 <- sorted order so the 3rd largest is 4 

The kth largest element 

Brute force approach: 

We would keep sorting the array and take the value at the kth array via look up

k is 3
so we would do 

return nums[k-1] to get the value this would be be slow depending on the time of python sorting 

O(n log n ) <- python complexity 


Approach:

Turn our nums into a heap 

the kth largest element will be at the top of the min heap and we can just pop
it 

array of len k 

compare value if len(heap) > k:
heappify.pop()


value = popped <- kth value

return value 

'''
