class Solutions():
    def missingnumber (self,arr):
        n =len(arr)

        Totalsum = (n*(n+1))/2
        sum =0

        for num in arr :
            sum = sum + num

        missing_number = Totalsum - sum
        print(int(missing_number))



obj = Solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
obj.missingnumber(arr)