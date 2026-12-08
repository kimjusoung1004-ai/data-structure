# def quick_sort(arr):
#     if Len(arr) <= 1:
#        return arr
#     pivot = arr[len(arr) // 2]
#     left = [x for x in arr if x < pivot]
#     middle = [x for x in arr if x = pivot]
#     right = [x for x in arr if x > pivot]
#     return quick_sort(left) + middle + quick_sort(right)

def quick_sort2(arr):
    n = len(arr)
    if n <= 1:
        return arr
    pivot = arr[n // 2]
    left,middle, right = [],[],[]
    for num in arr:
        if num < pivot:
            left.append(num)
        elif num > pivot:
            right.append(num)
        else:
            middle.append(num)
    return quick_sort2(left) + [pivot] + quick_sort2(right)

data = [145, 120, 10, 74, 155]

datal = quick_sort2(data)
print("원 데이터:", data)
print("정렬 후 :", datal) I