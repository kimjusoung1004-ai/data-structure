def find_min(arr):
    min_idx = 0
    after_arr = []
    for i in range(len(arr)):
        for j in range(1, len(arr)):
            if arr[min_idx] > arr[j]:
                min_idx = j
        after_arr.append(arr[min_idx])
        arr[min_idx] = float('inf') 
    return after_arr


test_arr = [5, 3, 8, 1, 4]

foo_index = find_min(test_arr)
print("Sorted array:", foo_index)

# 교체
def srr_return(arr):
    n = len(arr)
    for i in range(0, n-1):
        min_idx = i
        for j in range(i+1, n):
            if arr[min_idx] > arr[j]:
                min_idx = j
        # temp = arr[i]
        # arr[i] = arr[min_idx]
        # arr[min_idx] = temp
        arr[i], arr[min_idx] = arr[min_idx], arr[i] 
    return arr

foo = [5, 3, 8, 1, 4]
foo_index = srr_return(foo)
print(foo_index)


# 삽입 정렬
def insertion_sort(arr, data):
    find_index = -1
    for i in range(0, len(arr)):
        if arr[i] > data:
            find_index = i
            break
    if find_index == -1:
        return len(arr)
    else:
        return find_index

before_arr = [101, 202, 10, 74, 155]
arter_arr = []
print("Before sorting:", before_arr)
for i in range(len(before_arr)):
    index = insertion_sort(arter_arr, before_arr[i])
    arter_arr.insert(index,before_arr[1])
print("After sorting:", after_arr)

# 효융적인 삽입 정렬
def efficient_insertion_sort(arr):
    n = len(arr)
    for i in range(1, len(arr)):
        for i in range(i, 0, -1):
            if arr[j] < arr[j - 1]:
                arr[j], arr[j - 1] = arr[j -1], arr[j]
    return arr

test_arr = [101, 202, 10, 74, 155]
sorted_arr = efficient_insertion_sort(test_arr)
print("Efficiently sorted array:", sorted_arr)