class Solution:
    def isPalindrome(self, s: str) -> bool:

        s2 = []

        for ch in s:
            if ch.isalnum():
                s2.append(ch.lower())
        s2 = ''.join(s2)
        rev = s2[::-1]

        return s2 == rev


        