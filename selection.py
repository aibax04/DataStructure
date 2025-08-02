class Solutions ():
    def SelectionSort (self,arr):
        n = len (arr)

        for i in range (n) :
            min_idx = i 
            for j in range (i+1 , n):
                if arr[min_idx] > arr[j]:
                    min_idx = j

                arr[i] , arr[min_idx] = arr[min_idx] , arr[i]

        print(arr)

obj = Solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
obj.SelectionSort(arr)