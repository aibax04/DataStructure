class Solution():
    def kadanesalgo(self,arr):

        n = len(arr)
        i = 0
        maximum = arr[i]
        sum = 0


        for nums in arr:
            sum = sum + nums
            maximum = max(sum,maximum)
            if sum < 0 :
                sum = 0
        
        print (maximum)

obj = Solution()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
obj.kadanesalgo(arr)
            

