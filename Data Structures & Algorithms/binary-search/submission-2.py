class Solution:
    def search(self, nums: List[int], target: int) -> int:

        # pointers at the start and add of the array
        left = 0

        right = len(nums) - 1

        #if can they ever be eqaul to each other ?
        # what if the array is uneven 
        while left <= right:

            #get the mid index
            mid = left +(right - left) // 2

            #check if at the mid of nums if its equal to target

            if nums[mid] == target:
                #returning indeces 
                return mid
            
            if nums[mid] > target:
                #move the right pointer to mid to narrow search sapce
                right = mid - 1
            
            if nums[mid]< target:
                left = mid + 1


        #if nothing found 
            
        return -1
    