class Solutions():
    def frequency(self,arr,k):
        arr.sort()

        r,l = 0 , 0
        sum,total = 0 , 0

        while r < len(arr) :
            total = total + arr[r]

            while arr[r] * (r-l+1) > total + k :
                l = l + 1

            sum  = max (total , r-l+1)
            r = r + 1
            

        print (sum)

obj = Solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
k = int(input())
obj.frequency(arr,k)


        

        

        

obj = Solutions()
arr_input = input()
k = int(input())
arr = [int(x.strip()) for x in arr_input.split(',')]
obj.frequency(arr,k)


