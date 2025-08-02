class Solutions () :
    def min_jumps(self , arr):
        n = len(arr)
        jumps = 0
        max_reach = arr[0]
        steps = arr[0]

        for i in range (1,n):
            if i == n-1 :
                print(jumps+1)

                max_reach = max (max_reach, i + arr[i])
                
            
            
