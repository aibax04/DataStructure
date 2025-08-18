class Solutions(object):
    def smallestDivisor(self, arr, threshold):
        """
        :type nums: List[int]
        :type threshold: int
        :rtype: int
        """
        arr.sort()
        n = len(arr)
        low = 0
        high = n-1
        
        count = 0
        new = []
        while low >= high :
            mid = (low+high)//2
            for nums in arr :
                count += -(-nums//arr[mid])
            if count > threshold :
                low = mid+1
            else :
                new.append(arr[mid])
                high = mid -1
        ans = max(new)
        print (ans)
    
obj = Solutions()
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]
threshold = int(input())
obj.smallestDivisor(arr,threshold)
        

        

        

        