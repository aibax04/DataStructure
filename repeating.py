class Solutions():
    def repeatings(self,arr):

        n = len(arr)
        for i in range(n):
            while i+1 < n :
                if arr[i] == arr[i+1] :
                    arr.pop(i)
                    n -= 1
                else :
                    i += 1

        x = len(arr)
        print (x,arr)
                    

obj = Solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
obj.repeatings(arr)