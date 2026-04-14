# algorithms/sorting.py
import time

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            yield arr, 1, 0, f"Comparing elements at indices {j} and {j+1}"
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                yield arr, 0, 1, f"Swapped elements at indices {j} and {j+1}"
                swapped = True
            else:
                yield arr, 0, 0, f"No swap needed between indices {j} and {j+1}"
        
        if not swapped:
            break
    
    yield arr, 0, 0, "Sorting completed!"

def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        yield arr, 0, 0, f"Finding minimum element from index {i} to {n-1}"
        
        for j in range(i + 1, n):
            yield arr, 1, 0, f"Comparing element at {min_idx} with element at {j}"
            if arr[j] < arr[min_idx]:
                min_idx = j
                yield arr, 0, 0, f"New minimum found at index {min_idx}"
        
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            yield arr, 0, 1, f"Swapped elements at indices {i} and {min_idx}"
    
    yield arr, 0, 0, "Sorting completed!"

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        yield arr, 0, 0, f"Inserting element {key} into sorted portion"
        
        while j >= 0 and key < arr[j]:
            yield arr, 1, 0, f"Shifting element {arr[j]} to the right"
            arr[j + 1] = arr[j]
            j -= 1
            yield arr, 0, 1, "Element shifted"
        
        arr[j + 1] = key
        yield arr, 0, 0, f"Element {key} inserted at position {j+1}"
    
    yield arr, 0, 0, "Sorting completed!"

# Add more sorting algorithms (Merge Sort, Quick Sort, Heap Sort) similarly