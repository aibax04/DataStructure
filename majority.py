class Solutions():
    def majority(self,arr):

        n = len(arr)
        
        count = 0
        max_count = 0
        majority_num = 0
        for i in range (n-1):
            swapped = False
            for j in range (n-1-i):
                if arr[j+1] > arr[j]:
                    arr[j],arr[j+1] = arr[j+1],arr[j]
                    swapped = True

        for nums in arr :
            if nums == nums in arr :
                count = count + 1
                max_count = max(max_count,count)
                if max_count >= n/2 :
                    majority_num = nums
                    break
            else :
                count = 0
        print (majority_num)


obj = Solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
obj.majority(arr)
