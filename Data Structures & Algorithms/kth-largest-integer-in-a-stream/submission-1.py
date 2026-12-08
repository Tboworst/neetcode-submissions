import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.nums = nums
        self.k = k

        #make it a min heap
        heapq.heapify(nums)

        #pop the values until it i size of k
        #greater AND not eqaul
        #make sire to use self for this 
        while len(self.nums) > self.k:
            heapq.heappop(self.nums)
        


    def add(self, val: int) -> int:
        #adding the new value to the heap becomes k
        heapq.heappush(self.nums,val)

        #check if the len of the heap is greater, pop the value pop the smallest elements
        #keep the heap only contain k largest elements seen so far
        if len(self.nums) > self.k:
            heapq.heappop(self.nums)

        
        #return the value 
        return self.nums[0]

'''
COncern we had the heap actually adds first before popping in the add array so lets say our value added was smaller

it will add to the heap first before popping and if its smaller than our current kth then it will be popped mantaining that order 
Ex:

Now we add 2
Your concern was:
Wouldn't it pop 10, which would give us a smaller value?

Let's examine that.

We execute:
heapq.heappush(self.nums, 2)



Our heap now contains four values:
[2, 10, 12, 15]


We now execute:
heapq.heappop(self.nums)



It removes 2, NOT 10.

Why?

Because 2 is the smallest element in the heap.

Our remaining values:
[10, 12, 15]


The 3rd largest is still 10.


'''
        
