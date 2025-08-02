class Solution :
    def callbyref(self,a,b):
        new_a = a+1
        new_b = b+1
        print (new_a,new_b)
    
obj = Solution()
a = int(input())
b = int(input())
obj.callbyref(a,b)