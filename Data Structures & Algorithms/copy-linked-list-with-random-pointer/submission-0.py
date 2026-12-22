"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        nodeCopyMap = {}
        nodeIndexMap = {}
        copy = Node(0)
        newHead = copy
        
        curr = head
        index = 0
        while curr:
            copyNode = Node(curr.val) 
            copy.next = copyNode
            nodeCopyMap[index] = copyNode
            nodeIndexMap[curr] = index

            copy = copy.next
            curr = curr.next
            index += 1
        
        curr = head
        copy = newHead.next
        while curr:
            rnd = curr.random
            rndNodeIndex = nodeIndexMap.get(rnd)
            copyRandomNode = nodeCopyMap.get(rndNodeIndex)
            copy.random = copyRandomNode
            copy = copy.next
            curr = curr.next
        
        return newHead.next
        

        
