class solutions():
    def stocks(self,arr):
        n = len(arr)

        profit = 0
        max_profit = 0


        for i in range (n):
            for j in range (i,n):
                if arr[i] > arr[j]:
                    profit = 0

                elif arr[i] < arr[j] :
                    profit = arr[j] - arr[i]
                    max_profit = max(profit,max_profit)

        print (max_profit)

obj = solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
obj.stocks(arr)
                

