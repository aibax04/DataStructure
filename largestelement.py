class Solution ():
    def largestElement(sel,arr):
        
        largest_num = 0

        n = len(arr)

        for num in arr :
            if num > largest_num:
                largest_num = num
                
                

        print(largest_num)

obj = Solution()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
obj.largestElement(arr)