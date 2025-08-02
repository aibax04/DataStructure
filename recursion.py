class Solution:
    def print_numbers_recursive(self, n, current=1):
        n = int(input("Enter a number: "))
        if current > n:
            return

        print(current, end=" ")

        

        self.print_numbers_recursive(n, current + 1)