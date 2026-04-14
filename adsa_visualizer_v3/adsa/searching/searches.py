from typing import List, Dict, Generator

def linear_search_steps(arr, key):
    a = arr[:]
    yield {'type':'start','array':a.copy(),'desc':'linear start'}
    for i, v in enumerate(a):
        yield {'type':'check','array':a.copy(),'i':i,'desc':f'check index {i}'}
        if v == key:
            yield {'type':'found','array':a.copy(),'i':i,'desc':f'found at {i}'}
            return
    yield {'type':'not_found','array':a.copy(),'desc':'not found'}

def binary_search_steps(arr, key):
    a = sorted(arr)
    l = 0
    r = len(a)-1
    yield {'type':'start','array':a.copy(),'desc':'binary start (array sorted copy)'}
    while l <= r:
        m = (l+r)//2
        yield {'type':'check','array':a.copy(),'i':m,'desc':f'check middle {m}'}
        if a[m] == key:
            yield {'type':'found','array':a.copy(),'i':m,'desc':f'found at {m}'}
            return
        elif a[m] < key:
            l = m+1
        else:
            r = m-1
    yield {'type':'not_found','array':a.copy(),'desc':'not found'}
