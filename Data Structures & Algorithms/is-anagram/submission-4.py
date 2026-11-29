class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sorted_s: str = sorted(s)
        sorted_t: str = sorted(t)

        return sorted_s == sorted_t

