from typing import List, Dict, Generator
import time

def _yield_state(a, typ='state', **kwargs):
    return {'type': typ, 'array': a.copy(), **kwargs}

def bubble_sort_steps(arr: List[int]) -> Generator[Dict, None, None]:
    a = arr[:]
    n = len(a)
    yield _yield_state(a, 'start', desc='bubble start')
    for i in range(n):
        for j in range(0, n-i-1):
            yield _yield_state(a, 'compare', i=j, j=j+1, desc=f'compare {j} and {j+1}')
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
                yield _yield_state(a, 'swap', i=j, j=j+1, desc=f'swap {j} and {j+1}')
    yield _yield_state(a, 'done', desc='sorted')

def selection_sort_steps(arr):
    a = arr[:]
    n = len(a)
    yield _yield_state(a, 'start', desc='selection start')
    for i in range(n):
        min_i = i
        for j in range(i+1, n):
            yield _yield_state(a, 'compare', i=min_i, j=j, desc=f'compare min {min_i} with {j}')
            if a[j] < a[min_i]:
                min_i = j
                yield _yield_state(a, 'select', i=min_i, desc=f'new min {min_i}')
        if min_i != i:
            a[i], a[min_i] = a[min_i], a[i]
            yield _yield_state(a, 'swap', i=i, j=min_i, desc=f'swap {i} and {min_i}')
    yield _yield_state(a, 'done', desc='sorted')

def insertion_sort_steps(arr):
    a = arr[:]
    n = len(a)
    yield _yield_state(a, 'start', desc='insertion start')
    for i in range(1, n):
        key = a[i]
        j = i - 1
        yield _yield_state(a, 'select', i=i, desc=f'key at {i}')
        while j >= 0 and a[j] > key:
            yield _yield_state(a, 'compare', i=j, j=i, desc=f'compare {j} and key')
            a[j+1] = a[j]
            yield _yield_state(a, 'move', i=j+1, from_idx=j, desc=f'move {j} to {j+1}')
            j -= 1
        a[j+1] = key
        yield _yield_state(a, 'insert', i=j+1, desc=f'insert key at {j+1}')
    yield _yield_state(a, 'done', desc='sorted')

def merge_sort_steps(arr):
    a = arr[:]
    n = len(a)
    yield _yield_state(a, 'start', desc='merge start')
    # iterative bottom-up merge producing states for visualization
    width = 1
    while width < n:
        for left in range(0, n, 2*width):
            mid = min(left+width, n)
            right = min(left+2*width, n)
            L = a[left:mid]
            R = a[mid:right]
            i=j=0
            k=left
            while i < len(L) and j < len(R):
                yield _yield_state(a, 'compare', i=left+i, j=mid+j, desc='merge compare')
                if L[i] <= R[j]:
                    a[k] = L[i]; i += 1
                else:
                    a[k] = R[j]; j += 1
                k += 1
                yield _yield_state(a, 'merge_step', desc='merge step')
            while i < len(L):
                a[k] = L[i]; i += 1; k += 1
                yield _yield_state(a, 'merge_step', desc='merge leftover L')
            while j < len(R):
                a[k] = R[j]; j += 1; k += 1
                yield _yield_state(a, 'merge_step', desc='merge leftover R')
        width *= 2
    yield _yield_state(a, 'done', desc='sorted')

def quick_sort_steps(arr):
    a = arr[:]
    n = len(a)
    yield _yield_state(a, 'start', desc='quick start')
    # use explicit stack to control steps
    stack = [(0, n-1)]
    while stack:
        low, high = stack.pop()
        if low >= high: 
            continue
        pivot = a[high]
        i = low
        yield _yield_state(a, 'pivot', i=high, desc=f'pivot at {high}')
        for j in range(low, high):
            yield _yield_state(a, 'compare', i=j, j=high, desc=f'compare {j} with pivot')
            if a[j] < pivot:
                a[i], a[j] = a[j], a[i]
                yield _yield_state(a, 'swap', i=i, j=j, desc=f'swap {i} and {j}')
                i += 1
        a[i], a[high] = a[high], a[i]
        yield _yield_state(a, 'swap', i=i, j=high, desc=f'place pivot at {i}')
        stack.append((low, i-1))
        stack.append((i+1, high))
    yield _yield_state(a, 'done', desc='sorted')

def heap_sort_steps(arr):
    a = arr[:]
    n = len(a)
    yield _yield_state(a, 'start', desc='heap start')
    def heapify(end, i):
        left = 2*i+1
        right = 2*i+2
        largest = i
        if left < end and a[left] > a[largest]:
            largest = left
        if right < end and a[right] > a[largest]:
            largest = right
        if largest != i:
            a[i], a[largest] = a[largest], a[i]
            yield _yield_state(a, 'swap', i=i, j=largest, desc=f'heapify swap {i} and {largest}')
            yield from heapify(end, largest)
    # build heap
    for i in range(n//2 -1, -1, -1):
        yield from heapify(n, i)
    for end in range(n-1, 0, -1):
        a[0], a[end] = a[end], a[0]
        yield _yield_state(a, 'swap', i=0, j=end, desc=f'swap root and {end}')
        yield from heapify(end, 0)
    yield _yield_state(a, 'done', desc='sorted')
