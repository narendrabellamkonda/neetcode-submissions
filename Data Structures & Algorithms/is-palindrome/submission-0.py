class Solution:
    def isPalindrome(self, s: str) -> bool:
        newstr=''
        rev=""
        for c in s:
            if c.isalnum():
                newstr +=c.lower()
        return newstr==newstr[::-1]
        