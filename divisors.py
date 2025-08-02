class Solutions ():
    def sum_of_divisors(self , n):
        sum = 0
        i = 1
        for i in range(1, n+1):

            sum = sum + ((n // i) * i)
            i = i + 1
        print (sum)

obj = Solutions()
n = int(input("Enter a number: "))
obj.sum_of_divisors(n)


