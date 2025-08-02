class Solutions():
    def fib(self , n , f):
        f[1] = 1
        f[2] = 1
        for i in range (3,n+1):
            f[i] = f[i-1] + f[i-2]
            print (f[n])

obj = Solutions()
n = int(input())
f = [0]* (n+1)
obj.fib(n,f)