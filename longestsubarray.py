class Solutions():
    def longestsubarray(self, arr, k):
        n = len(arr)
        max_subarray = 0

        for i in range(n):
            sub = []
            current_sum = 0

            for j in range(i, n):
                sub.append(arr[j])
                current_sum += arr[j]

                if current_sum == k:
                    max_subarray = max(max_subarray, len(sub))
                    

        print(max_subarray)

obj = Solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
k = int(input())
obj.longestsubarray(arr,k)


