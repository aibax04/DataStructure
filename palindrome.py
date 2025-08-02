class Solution():
    def palindrome(self,n):
        original_n = n
        reversed_n = 0
        if n == 0:
            print("True")
        

        if n < 0 :
            print ("False")
            

        while n > 0:
            digit = n % 10
            reversed_n = reversed_n * 10 + digit
            n = n // 10
        
        if original_n == reversed_n:
            print("True")
        else:
            print("False")

obj = Solution()
n = int(input())
obj.palindrome(n)

