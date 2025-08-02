class Solutions():
    def zerosinend(self,arr):

        n = len(arr)
        count = 0

        for i in range (n):
            while i < n :
                if arr[i] == 0 :
                    count += 1
                    arr.pop(i)
                    n -= 1
                else :
                    i += 1
        for j in range (count) :
            arr.append(0)
            

            
        print (arr)

obj = Solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
obj.zerosinend(arr)
