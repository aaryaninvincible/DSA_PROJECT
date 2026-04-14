# algorithms/searching.py

def linear_search(arr, target):
    for i in range(len(arr)):
        yield i, 1, f"Checking element at index {i}: {arr[i]}"
        if arr[i] == target:
            yield i, 0, f"Target {target} found at index {i}!"
            return
    
    yield -1, 0, f"Target {target} not found in the array"

def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    
    while low <= high:
        mid = (low + high) // 2
        yield mid, 1, f"Checking middle element at index {mid}: {arr[mid]}"
        
        if arr[mid] == target:
            yield mid, 0, f"Target {target} found at index {mid}!"
            return
        elif arr[mid] < target:
            yield mid, 0, f"Target is greater than {arr[mid]}, searching right half"
            low = mid + 1
        else:
            yield mid, 0, f"Target is less than {arr[mid]}, searching left half"
            high = mid - 1
    
    yield -1, 0, f"Target {target} not found in the array"