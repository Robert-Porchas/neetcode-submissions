class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set() # a hashset to see all the current values
        for number in nums:
            seen.add(number)
        longest = 0
        for number in seen:
            # now iterate through hashset to check
            if number - 1 not in seen:
                # then we know this is the beginning of a new sequence
                start = number
                currLongest = 1
                while(start + 1 in seen):
                    start += 1
                    currLongest += 1
                if currLongest > longest:
                    longest = currLongest
        return longest