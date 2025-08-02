class Solutions():
    def rotatearray(self, arr ,k):
        n = len(arr)

        k = k % n
        arr[:] = arr[-k:] + arr[:-k]
        

obj = Solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
k = int(input())
obj.rotatearray(arr,k)