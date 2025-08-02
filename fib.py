class Solution:
    def fib(self, f, n: int) -> int:
        f[1] = 1
        f[2] = 1
        for i in range(3, n + 1):
            f[i] = f[i - 1] + f[i - 2]
        return f[n]

n = int(input())               # Input the value of n
f = [0] * (n + 1)              # Initialize list with size n+1
obj = Solution()
print(obj.fib(f, n))          # Output the nth Fibonacci number
