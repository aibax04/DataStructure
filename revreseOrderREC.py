class Solutions():
    def reverseOrder(self , n):

        i = n

        if i < 1:
            print("End of recursion")

        print(i, end=' ')
        self.reverseOrder(n - 1)
        


