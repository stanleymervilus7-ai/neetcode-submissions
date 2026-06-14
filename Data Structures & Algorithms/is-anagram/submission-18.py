class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False 

        t_dict = Counter(t)

        s_dict = Counter(s)

        return t_dict == s_dict
        