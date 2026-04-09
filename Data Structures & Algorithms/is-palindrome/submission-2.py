class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        temp = ""
        for words in s:
            if words in "abcdefghijklmnopqrstuvwxyz1234567890":
                temp += words
        if temp == temp[::-1]:
            return True
        else:
            return False