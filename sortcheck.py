class Solutions():
    def sortedArray(self,arr):

        

        n = len(arr)
        for i in range(n):
            while i+1 < n :
                if arr[i] <= arr[i+1] or min(arr) == arr[i] and max(arr) == arr[i+1] or max(arr) == arr[i] and min(arr) == arr[i+1] and arr[i] >= arr[i+1]:
                    i += 1
                    arr is True
                    break
                else :
                    arr is False
                    break
        if arr is True :
            print("true")
        else :
            print("false")
            
        


    
                    
obj = Solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
obj.sortedArray(arr)

        

            