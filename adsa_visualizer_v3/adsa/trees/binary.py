from collections import deque

class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def build_complete_from_list(arr):
    if not arr:
        return None
    nodes = [Node(v) for v in arr]
    for i in range(len(arr)):
        left = 2*i + 1
        right = 2*i + 2
        if left < len(arr):
            nodes[i].left = nodes[left]
        if right < len(arr):
            nodes[i].right = nodes[right]
    return nodes[0]

def inorder_steps(root):
    def dfs(node):
        if node is None:
            return
        yield from dfs(node.left)
        yield {'type':'visit','node':node.val}
        yield from dfs(node.right)
    yield {'type':'start','desc':'inorder start'}
    yield from dfs(root)
    yield {'type':'done','desc':'inorder done'}

def preorder_steps(root):
    def dfs(node):
        if node is None: return
        yield {'type':'visit','node':node.val}
        yield from dfs(node.left)
        yield from dfs(node.right)
    yield {'type':'start','desc':'preorder start'}
    yield from dfs(root)
    yield {'type':'done','desc':'preorder done'}

def postorder_steps(root):
    def dfs(node):
        if node is None: return
        yield from dfs(node.left)
        yield from dfs(node.right)
        yield {'type':'visit','node':node.val}
    yield {'type':'start','desc':'postorder start'}
    yield from dfs(root)
    yield {'type':'done','desc':'postorder done'}
