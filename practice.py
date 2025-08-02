
arr_input = input()
arr = [int(x.strip()) for x in arr_input.split(',')]


neg_index = 1
pos_index = 0
com = []

for nums in arr :
    if nums > 0 :
        com.append(arr[pos_index])
        pos_index += 2
    else :
        com.append(arr[neg_index])
        neg_index += 2

print (com)


    
    



    













