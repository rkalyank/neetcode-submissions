class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sq = set(nums)
        longest = 0
        for num in sq:
            if num-1 not in sq:
                length = 1 
                while(num + length in sq):
                    length+=1
                longest = max(longest,length)
        
        return longest


