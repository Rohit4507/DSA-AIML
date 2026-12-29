class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if len(nums) == 0:
            return 0
        st = set(nums)
        res = 0
        for num in st:
            if (num - 1) not in st:
                curr = num
                length =1 

                while (curr+1) in st:
                    curr +=1
                    length+=1
                res = max(res, length)
        return res

        