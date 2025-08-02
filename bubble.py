class Solutions ():
    def bubbleSort(self,arr):
        n = len(arr)

        for i in range (n-1):
            swapped = False
            for j in range (n-1-i):
                if arr[j] > arr[j+1] :
                    arr[j+1] , arr[j] = arr[j] , arr[j+1]
                    swapped = True

        
        print (arr)


obj = Solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
obj.bubbleSort(arr)


