class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # result =[]
        # for i in range(len(nums)):
        #     if ((target -nums[i]) in  nums  )and nums.index(target -nums[i])!= i:
        #         result.append(i)
        #         result.append(nums.index(target -nums[i]))
        #         break
        # return result
        seen :dict[int ,int] =dict()
        for i ,x in enumerate(nums):
            complement =target - x
            if complement in seen:
                return(seen[complement] ,i)
            seen[x] = i
        return []