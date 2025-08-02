class solutions():
    def subarray(self, arr):
        n = len(arr)
        maximum = 0

        for i in range(n):
            sub = []
            for j in range(i, n):
                sub.append(arr[j])
                if len(sub) >= 2:
                    smallest = float('inf')
                    second_smallest = float('inf')
                    for num in sub:
                        if num < smallest:
                            second_smallest = smallest
                            smallest = num
                        elif num < second_smallest:
                            second_smallest = num
                    current_sum = smallest + second_smallest
                    maximum = max(maximum, current_sum)

        print(maximum)

        

obj = solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
obj.subarray(arr)
