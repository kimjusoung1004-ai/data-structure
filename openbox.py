# def open_box() :
#     global count
#     count -= 1
#     print("count:", count)
#     if count == 0:
#        return
#     open_box()
#     print("The box is now open, count:", count)


# count = 10
# open_box()

# 0(1)time complexity
# sum = 0 
# for n in range(10, 0 -1):
#     sum += n
    
# print(sum)


# 0(1)time complexity
# def sum_numbers(n,m):
#     if n>m:
#         max=n
#         min=m
#     else:
#         max=m
#         min-n
#     foo = ((min+max)*max)/2
#     print(foo)

# sum_numbers(1, 100000000)

def count_down(n):
    if n <= 0:
        print("Countdown finished!")
        return
    print(n)
    m = n-1
    count_down(m)# count_down callback

count_down(5)

def print_star(num):
    if num > 0:
        print_star(num-1)# callback
        print("*"*num)
        
print_star(5)

def gugu(dan,num=1):
   print("%d X %d = %d" %(dan, num, dan*num))
   if num < 9:
       gugu(dan,num +1)# callback


for i in range(2, 10):
    gugu(i)


def pow(base, exponent):
    if exponent == 0:
        return 1
    else:
        print("base:", base, "exponent:", exponent)
        return base * pow(base, exponent -1) # pow callback

print(pow(2,4))

def arr_sum(arr, n):
    if n <= 0:
       return 0
    else:
       return arr[n - 1] + arr_sum(arr, n - 1) # arr_sum callback

foo = [1, 2, 3, 4, 5]
arr_sum(foo, len(foo))

def fibonacci(n):
    if n <= 1:
       return n
    else:
       return fibonacci(n - 1) + fibonacci(n - 2) # fibonacci callback

print(fibonacci(5))