class Solutions():
    def rearrange(self,arr):

        n = len(arr)
        pos = []
        neg = []
        comb = []
        x = 0
        y = 0

        for nums in arr :
            if nums > 0 :
                pos.append(nums)
            else :
                neg.append(nums)

        for i in range (n):
            if i % 2 == 0 :
                comb.append(pos[x])
                x += 1
            else :
                comb.append(neg[y])
                y += 1
        print (comb)

obj = Solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
obj.rearrange(arr)

