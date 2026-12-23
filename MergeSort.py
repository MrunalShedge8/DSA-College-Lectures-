# 1. Sort the following data using merge sort algorithm [28, 17, 44, 5, 10, 81, 11]
def merge_sort(arr):
    if len(arr)<=1:
        return arr
    mid=len(arr)//2
    left=arr[:mid]
    right=arr[mid:]

    left=merge_sort(left)
    right=merge_sort(right)
    return merge(left,right)

def merge(left,right):
    i=0
    j=0
    result=[]

    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            result.append(left[i])
            i=i+1
        else:
            result.append(right[j])
            j=j+1

    while i<len(left):
        result.append(left[i])
        i=i+1

    while j<len(right):
        result.append(right[j])
        j=j+1

    return result

arr=[28,17,44,5,10,81,11]
arr=merge_sort(arr)
print("sorted array: ",arr)                    