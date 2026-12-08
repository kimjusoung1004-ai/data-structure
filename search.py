def linear_search(arr, target):
    position = 1
    size = len(arr)
    for i in range(size):
        if arr[i] == target:
            position = 1
            break
    print()
    return position

data = [10, 20, 30, 40, 50]
taget_value = 0

target_value = input("Enter the target value to search: ")
print(data)
position = linear_search(data, target_value)
print(position)
if position == -1:
    print(target_value, "not found in the array.")
else:
    print(target_value, "found at index", position)
##########################################################

def binary_search(arr, taget):
    pos = -1
    start = 0
    end = len
    while start <= end:
        mid = (start + end) // 2
        if taget == arr[mid]:
            return mid
        elif taget > arr[mid]:
            start = mid + 1
        else :
            end = mid - 1
    return pos 

print("Binary Search Example")
data = [10, 20, 30, 40, 50]
target1 = 0
target1 = int(input("Enter the target value to search: "))
position = binary_search(data, target1)
if position == -1:
    print(target1, "not found in the array.")
else:
    print(target1, "found at index", position)



