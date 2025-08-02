class Solutions():
    def insertionSort(self , arr):

        n = len(arr)

        for i in range (n) :
            j = i
            while j>0 and arr[j] < arr[j-1] :
                arr[j], arr[j-1] = arr[j-1], arr[j]
                j -= 1

        print (arr)

obj = Solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
obj.insertionSort(arr)

