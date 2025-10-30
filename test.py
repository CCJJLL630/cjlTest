
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0,n-i-1):
            if arr[j + 1] < arr[j]:
                arr[j],arr[j+1] = arr[j+1],arr[j]
    return arr

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    middle = [x for x in arr if x == pivot]
    left = [x for x in arr if x < pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

if __name__ == "__main__":
    arr = [1,2,6,3,6,8,4,3,352,234,64,74,553,2,34]
    print(bubble_sort(arr))
    print(quick_sort(arr))