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
        
