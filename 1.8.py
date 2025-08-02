import math

class Solution() :
    def evenlyDivides(self, n):
        original_n = n
        count = 0
        s_n = str(n)
        for char_digit in s_n:
            digit_value = int(char_digit)
            if digit_value != 0 and original_n % digit_value == 0:
                count += 1
        print(count)

obj = Solution()
n = int(input())
obj.evenlyDivides(n)