class Solution:
    def isPalindrome(self, s: str) -> bool:

        s = "".join(char.lower() for char in s if char.isalnum())
        reversedS = s[::-1]
        return s == reversedS
              