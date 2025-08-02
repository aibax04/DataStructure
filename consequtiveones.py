class Solutions():
    def consequtive(self,arr):

        current_count = 0
        max_count = 0

        for nums in arr :
            if nums == 1 :
                current_count += 1
                max_count = max(max_count,current_count)

            else :
                current_count = 0

        print (max_count)

obj = Solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
obj.consequtive(arr)
