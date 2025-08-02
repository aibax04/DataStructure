class Solutions():
    def fact(self , n):
        factorial = 1

        for i in range(1, n + 1):
            factorial *= i
            if factorial > n :
                break
                print("Factorial exceeds the number")
            elif factorial <= n :
                print(factorial, end=' ')

                i = i + 1
obj = Solutions()
n = int(input("Enter a number: "))
obj.fact(n)
        
    
    
