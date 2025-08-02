class Solutions():
    def sum(self , n):

        sum = 0

        i =  1
        for i in range (1 , n+1):
            sum = sum + (i**3)
            i = i + 1

        print (sum)

obj = Solutions()
n = int(input("Enter a number: "))
obj.sum(n)