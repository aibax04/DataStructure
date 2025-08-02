class Solutions ():
    def printGFG(self , n):
        i =  1

        if i > n :
            return
        
        print("GFG", end='')
        self.printGFG(n - 1)
            


       