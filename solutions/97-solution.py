import sys
from collections import deque

class Node:
    __slots__ = ('val', 'left', 'right')
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def build_tree(tokens):
    if not tokens or tokens[0] == 'N':
        return None
    root = Node(int(tokens[0]))
    q = deque([root])
    i = 1
    n = len(tokens)
    while q and i < n:
        node = q.popleft()
        # left child
        if i < n:
            t = tokens[i]; i += 1
            if t != 'N':
                node.left = Node(int(t))
                q.append(node.left)
        # right child
        if i < n:
            t = tokens[i]; i += 1
            if t != 'N':
                node.right = Node(int(t))
                q.append(node.right)
    return root

def inorder_to_dll(root):
    stack = []
    curr = root
    prev = None
    head = None
    while stack or curr:
        while curr:
            stack.append(curr)
            curr = curr.left
        node = stack.pop()
        if prev is None:
            head = node
        else:
            prev.right = node
            node.left = prev
        prev = node
        curr = node.right
    tail = prev
    return head, tail

def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    m = int(data[0])
    tokens = data[1:1 + m]
    root = build_tree(tokens)
    head, tail = inorder_to_dll(root)
    forward = []
    node = head
    while node:
        forward.append(str(node.val))
        node = node.right
    backward = []
    node = tail
    while node:
        backward.append(str(node.val))
        node = node.left
    sys.stdout.write(' '.join(forward) + '\n' + ' '.join(backward))

if __name__ == "__main__":
    solve()