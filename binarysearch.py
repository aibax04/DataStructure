class Solutions () :
    def binarysearch(self,arr,target):

        

        n = len(arr)

        low = 0
        high = n-1

        for i in range (n):
            mid = int((low+high)/2) 
            if arr[mid] == target :
                print (mid) 
                break
            elif arr[mid] > target :
                high = mid -1 
            elif arr[mid] < target :
                low = mid + 1
            if low > high:
                print ("-1")
                break
    
obj = Solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
target = int(input())
obj.binarysearch(arr,target)
    
            


