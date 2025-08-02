
arr = list(input("Enter a string: "))
n = len(arr)

left = 0
right = n - 1

while left < right :
    arr[left], arr[right] = arr[right], arr[left]
    left += 1
    right -= 1

output_string = ", ".join(arr)

print(output_string)

