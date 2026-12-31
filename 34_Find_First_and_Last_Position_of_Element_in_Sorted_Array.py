class Solution:
    def lower_bound(self ,nums  ,target ):
        low ,high ,ans =0 ,len(nums)-1 ,-1

        while low <=high :
            mid = (low+high)// 2

            if nums[mid] <target :
                low =mid +1
            else :
                ans =mid
                high =mid-1
        return ans

    def upper_bound(self ,nums  ,target ):
        low ,high ,ans =0 ,len(nums)-1 ,-1

        while low <=high :
            mid = (low+high)// 2

            if nums[mid] >target :
                ans =mid
                high = mid-1
            else :
                
                low =mid+1
        return ans
    
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        
        first =self.lower_bound(nums  ,target )

        if first == -1 or nums[first] != target:
            return[-1 ,-1]
        last =self.upper_bound(nums  ,target ) -1

        return [first ,last]