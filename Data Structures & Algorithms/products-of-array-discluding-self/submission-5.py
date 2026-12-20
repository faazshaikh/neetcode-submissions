class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        #brute force method

        # final = []

        # for i in range(len(nums)):
        #     product = 1
        #     for j in range(len(nums)):
        #         if i != j:
        #             product = nums[j] * product

        #     final.append(product)

        # return final


        # Efficent Method

        product = 1
        dic = {}
        final = []

        # left product loop
        for i in range(len(nums)):
            dic[i] = [product, 1]
            product = product * nums[i]


        rproduct = 1


        #right product loop
        for i in range(len(nums) - 1, -1, -1):
            dic[i] = dic[i][0] * rproduct
            rproduct = rproduct * nums[i]


        for value in dic.values():
            final.append(value)



        return final









