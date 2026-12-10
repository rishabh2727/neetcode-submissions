class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        # find all subarrays for an array
        # and then check their sum,
        # if sum equal to k, increase count by 1

        # how to find all subarrays, I could do it using backtracking.
        # or just take one element, have a running total, keep adding element
        # to the sum till it reaches k,
        # nums = [2,-1,1,2], k = 2
        # prefix_sum = [2,1,2,4]
        # Subarray Sum = Current Prefix - Previous Prefix
        # Previous Prefix = Current Prefix - Subarray Sum
        # look for this previous prefix in the hashmap.
        # its possible that previous prefix has more than one occurence
        # in hashmap, that means we can create that many valid subarrays,
        # so increase count by its frequence in the dict

            
        mp = {0:1}
        cur_sum = 0
        count = 0

        for n in nums:
            cur_sum += n
            # have I seen Previous Prefix = cur_sum - Subarray Sum(k)
            count += mp.get((cur_sum-k),0)
            if cur_sum in mp:
                mp[cur_sum] += 1
            else:
                mp[cur_sum] = 1

        return count




# prefix_sum = [2,1,2,4]
# nums = [2,-1,1,2], k = 2
# cur_sum = 2
# look for 0. 0 is in the mp, increment count,count = 1
# store current prefix which is current sum in hashmap , mp = {0:1,2:1}

# cur_sum = 1
# look for 1-2 = -1, not found
# mp = {0:1,2:1,1:1}

# cur_sum = 2
# required = 2-2 = 0, mp has 0
# mp = {0:1,2:2,1:1}
# increment count by 1, count = 2

# cur_sum = 4
# required = 4-2 = 2
# 2 exists twice in mp, so count += 2





        
        # store the prefix amounts in hashmap












# for the brute force approach
# TC = fix one element, and go through the rest of the elements
# n + n-1 + n-2 + n-3, this becomes an arithmetic series.
# we have two nested loops, this becomes O(n^2)
# Space Complexity: O(1) because you only use count, running_total, i, and j.
# not creating another data structure that grows with the input.


# nums = [2,-1,1,2], k = 2
# rt = 0, i = 0, j = 0
# rt = 2, rt == k, count = 1

# i = 0, j = 1, 
# rt = 2 + (-1) = 1
# rt != k

# i = 0, j = 2
# rt = 1 + 1 = 2
# count = 2

# i = 0, j = 3
# rt = 2 + 2 = 4
# rt != k

# i = 1, j = 1
# rt = -1
# rt != k

# i = 1, j = 2
# rt = -1 + 1 = 0
# rt != k
















        