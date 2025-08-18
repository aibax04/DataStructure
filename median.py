class solutions ():
    def median (self,nums1,nums2):
        arr = nums1 + nums2
        arr.sort()
        n = len(arr)
        
        if n % 2 == 0 :
            median = float((arr[n/2] + arr[(n/2)-1])/2)
        else :
            median = arr[n/2]

        print(median)

