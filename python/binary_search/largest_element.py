def first_not_smaller(arr: list[int], target: int) -> int:
    left = 0
    right = len(arr) - 1
    
    while(left <= right):
        mid = (left + right)//2
        if arr[mid] == target:
            if mid > 0 and arr[mid - 1] == target:
                right = mid - 1
            else:
                return mid
        elif arr[mid] > target:
            if mid > 0 and arr[mid - 1] > target:
                right = mid - 1
            else:
                return mid
        elif arr[mid] < target:
            left = mid + 1
    
    return -1

if __name__ == "__main__":
    arr = [1,2,2,2,2,2,2,3,5,8,8,10]
    target = 2
    res = first_not_smaller(arr, target)
    print(res)
