class Solution():
    def secondlargest(self,arr):

        count = 0
        max_num = 0
        
        for num in arr :
            if num > max_num:
                max_num = num

        for num in arr:
            if num == max_num:
                count += 1
        
        while count > 0 :
            arr.remove(max_num)
            count -= 1
        
        new_max_num = 0

        for num in arr :
            if num > new_max_num:
                new_max_num = num

        
        print(new_max_num)

        
obj = Solution()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
obj.secondlargest(arr)