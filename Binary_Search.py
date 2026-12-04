
# arr = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]

# target = int(input("Enter number to search: "))

# low = 0
# high = len(arr) - 1

# while low <= high:
#     mid = (low + high) // 2

#     if arr[mid] == target:
#         print("Element found at index", mid)
#         break
#     elif arr[mid] < target:
#         low = mid + 1
#     else:
#         high = mid - 1
# else:
#     print("Element not found")
# #

def binary_search(arr,target):
  low = 0
  high = len(arr) - 1

  while low <= high:
    mid = (low + high) // 2

    if arr[mid] == target:
     return mid
    elif arr[mid] < target:
        low = mid + 1

    else:
        high = mid - 1
  return -1

arr =[10,20,30,40,50]
target=30

result=binary_search(arr,target)

print(result)