class Solutions():
    def nextpermutation(self, arr):
        n = len(arr)
        ind = -1

        # Step 1: Find the first decreasing element from the end
        for i in range(n - 2, -1, -1):
            if arr[i] < arr[i + 1]:
                ind = i
                break

        # Step 2: If no such index found, reverse the entire array
        if ind == -1:
            arr.reverse()
            print(arr)
            return

        # Step 3: Find the next larger element to swap with arr[ind]
        for i in range(n - 1, ind, -1):
            if arr[i] > arr[ind]:
                arr[i], arr[ind] = arr[ind], arr[i]
                break

        
        arr[ind + 1:] = reversed(arr[ind + 1:])

        print(arr)


obj = Solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
obj.nextpermutation(arr)



