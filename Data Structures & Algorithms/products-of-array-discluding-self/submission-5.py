class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # brute force approach?
        # return a new array, not the same,.
        # product of all elements except the element itself.
        # if list contains one 0, value of all elements will be zero, except 
        # element that is zero.              
        # if array contains more than one zero, all elements will be zero.
        product = 1
        zero_count = 0
        for n in nums:
            if n == 0:
                zero_count += 1
                continue
            product *= n

        if zero_count > 1:
            return len(nums)*[0]
    # if array has one zero, all elements except zero will be zero
    # and zero itself will be the product.
        output = []
        for n in nums:
            if zero_count == 1:
                if n == 0:
                    output.append(product)
                else:
                    output.append(0)
            if zero_count == 0:
                new_n = product//n
                output.append(new_n)
        
        return output


        
        






    

        

