class Solutions():
    def linearsearch(self,arr,k):
        
        n = len(arr)
        for i in range (n) :
            if arr[i] == k :
                print ("True")
                break
            else :
                print ("False")


obj = Solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
k = int(input())
obj.linearsearch(arr,k)
