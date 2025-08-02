class Solutions():
    def mergeSort (self,arr):

        n = len(arr)
        low = 0
        high = n-1

        while n > 1 :
            mid = int((low + high) / 2)
            for i in range (mid) :
                if arr[i] > arr[i+1]:
                    arr[i] , arr [i+1] = arr[i+1] , arr[i]
                    for j in range (mid,high+1):
                        if arr[j] > arr[j-1]:
                            arr[j] , arr [j-1] = arr[j-1] , arr[j]

        new_arr = arr
        print (new_arr)

obj = Solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
obj.mergeSort(arr)
