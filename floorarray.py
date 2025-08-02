class Solution:
    def findFloor(self, arr, target):
        
        n = len(arr)
        sub =[]
        max_store = 0
        
        for i in range (n):
            if target - arr[i] >= 0 :
                sub.append(arr[i])
        
        l = len(sub)
        
        if l == 0 :
            return -1
        else :
            x = max(sub)
            for j in range (n) :
                if arr[j] == x :
                    store = j
                    max_store = max(max_store,store)
                    
            return max_store
                
                
            
                
        
        
        
        
                    
                    
                
                
                
        