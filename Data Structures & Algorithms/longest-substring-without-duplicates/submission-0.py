class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0 or len(s) == 1:
            return len(s)
        left = 0
        right = 0 # these will be the places to be looking at currently
        seen = set()
        maxLength = 0
        currLength = 0
        while right != len(s):
            while s[right] in seen:
                seen.discard(s[left])
                left += 1
                currLength -= 1
                if left == right:
                    continue
            seen.add(s[right])
            right += 1
            currLength += 1
            maxLength = max(currLength, maxLength)
        return maxLength

