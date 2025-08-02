class Solutions:
    def hashing(self, arr):

        n = len(arr)




        hashlist = [0] * (n+1)

        for num in arr:
            if num >0 or num <= n :
                hashlist[num] += 1
        print(hashlist[1:])

            
            

obj = Solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
obj.hashing(arr)