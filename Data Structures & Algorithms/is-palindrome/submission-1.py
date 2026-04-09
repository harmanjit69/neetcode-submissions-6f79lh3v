class Solution:
    def isPalindrome(self, s: str) -> bool:
        temp = ""
        for words in s:
            if words in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890":
                temp += words.lower()
        if temp == temp[::-1]:
            return True
        else:
            return False