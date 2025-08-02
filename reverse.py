class Solution(object):
    def reverse(self, x):
        reversed_num = 0
        
        MAX_INT = 2**31 - 1
        MIN_INT = -2**31

        is_negative = False
        if x < 0:
            is_negative = True
            x = abs(x)

        if x == 0:
            return 0
            
        while x > 0:
            digit = x % 10

            if not is_negative:
                if reversed_num > MAX_INT // 10 or \
                   (reversed_num == MAX_INT // 10 and digit > 7):
                    print(0)
            else: 
                if reversed_num > abs(MIN_INT) // 10 or \
                   (reversed_num == abs(MIN_INT) // 10 and digit > 8):
                    print(0)

            reversed_num = reversed_num * 10 + digit
            x //= 10
            
        final_reversed_num = -reversed_num if is_negative else reversed_num
        
        print (final_reversed_num)

obj = Solution()
x = int(input())
obj.reverse(x)