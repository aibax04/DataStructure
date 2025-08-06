
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]


n = len(arr)

for i in range (n):
    if arr[i] == max(arr) and i == n-1 or n ==1:
        print ("0")
        break
    
    elif arr[i] == max(arr) :
        print(i+1)




    
    



    













