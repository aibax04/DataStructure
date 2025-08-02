class Solutions ():
    def armstrong(self, n , x):


        count = len(str(abs(n)))  # Count the number of digits in n

        count = 0                 # count the number of digits using while loop
        temp_n = abs(n)
        while temp_n > 0:
            temp_n //= 10
            count += 1
        
        power = count

        sum_of_powers = 0

        for new_n in range (1 , n+1):
            x = n % 10
            sum_of_powers = sum_of_powers + (x ** power)
            n = n // 10

        if sum_of_powers == new_n:
            print("True")
        else:
            print("False")

obj = Solutions()
n = int(input("Enter a number: "))
x = 0
obj.armstrong(n, x)  

            
        
        