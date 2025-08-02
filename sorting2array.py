class Solutions ():
    def sorting2array(self,a,b):

        
        
        arr = a + b
        result = []
        l = len(arr)
        
        for x in range (l):
            min_idx = x
            for y in range (x+1,l):
                if arr[y] < arr[min_idx]:
                    min_idx = y
            arr[x], arr[min_idx] = arr[min_idx], arr[x]


        for i in range (l):
            if i == 0 or arr[i] != arr[i-1]:
                result.append(arr[i])
            
obj = Solutions()
a_input = input()
a = [int(x.strip()) for x in a_input.split(',')]
b_input = input()
b = [int(x.strip()) for x in b_input.split(',')]
obj.sorting2array(a,b)

