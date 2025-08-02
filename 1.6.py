class solution :
    def table(self,n):
        
        i = 10
        while i > 1 :
            print(n*i ,  end=" ")
            i -= 1
        print(n*i)


        
        

        
obj = solution()
n = int(input())  
obj.table(n)  
