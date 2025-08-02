class Solutions ():
    def twosum(self,arr,k) :

        n = len(arr)

        for i in range (n):
            for j in range (i+1,n):
                if arr[i] + arr[j] == k:
                    print (i,j)

                else :
                    print ("False")

obj = Solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
k = int(input())
obj.twosum(arr,k)
