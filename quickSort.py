# 2. Write a program to accept array elements from user and write a quick sort function to sort the array elements
def quick_sort(arr,low,high):
    if low<high:
        pivot=arr[low]
        i=low
        j=high

        while i<j:
            while i<high and arr[i]<=pivot: #move i right until we find a greater element than pivot
                i=i+1

            while arr[j]>pivot: #move j left to find element smaller than pivot
                j=j-1

            if i<j:
                arr[i],arr[j]=arr[j],arr[i] #swap if i and j haven't crossed eachother

        arr[low],arr[j]=arr[j],arr[low]

        quick_sort(arr, low, j-1)
        quick_sort(arr,j+1,high)
n=int(input("Enter number of elements: "))
arr=[]
for k in range(n):
    arr.append(int(input("Enter element: "))) 
quick_sort(arr,0,n-1)
print("Sorted array: ",arr)                   
