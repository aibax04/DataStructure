class Solutions():
    def single_number(self,arr):
        
        def singleNumber(nums):
    result = 0
    for num in nums:
        result ^= num
    return result

obj = Solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
obj.single_number(arr)