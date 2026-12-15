class Solution(object):
    def isPalindrome(self, x):
        

        if x < 0:
            return False

        org = x
        sum = 0
        while x > 0:
            digit = x % 10
            sum = sum * 10 + digit
            x //= 10
        
        if org == sum:
            return True
        else:
            return False