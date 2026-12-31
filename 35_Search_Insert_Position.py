class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        #lowerbound
        low  ,high ,ans = 0 ,len(nums)-1 ,len(nums)
        while low<=high:
            mid = (low+high)//2
            if nums[mid] < target :
                
                low = mid +1
            elif nums[mid] >= target :
                ans =mid
                high =mid -1
        return ans