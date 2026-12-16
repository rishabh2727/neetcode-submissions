class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        # brute force approach?

# nums = [2,1,5,1,5,3]
# [2,1,5,1,5] sum = 14 if it goes over target, break save the subarray with its sum
# [1,5,1,5] sum = 12, goes over target, break
# [5,1,5] sum = 11 goes over target, break

# save the subarray with its sum in a map?
        left = 0
        cur_sum = 0
        res = float('inf')
        for right in range(len(nums)):
            cur_sum += nums[right]
            while cur_sum >= target:
                res = min(res,right-left+1)
                cur_sum -= nums[left]
                left += 1
        
        return res if res < float('inf') else 0

# [2,1,5,1,5,3], target = 10
# left = 0, right = 0, cur_sum = 2

# left = 0, right = 4, cur_sum = 14
# res = right-left+1= 5, cur_sum = 14-2 = 12
# left = 1

# left = 1, right = 4, cur_sum = 12
# res = 4-1+1 = 4, cur_sum = 12-1 = 11
# left = 2

# left = 2, right = 4, cur_sum = 11














        