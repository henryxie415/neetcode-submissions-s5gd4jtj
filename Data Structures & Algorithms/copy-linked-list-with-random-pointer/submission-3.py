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
        #use a hashmap to make a copy of the nodes 
        temp = {None:None}
        curr = head 
        while curr:
            temp[curr] = Node(curr.val)
            curr = curr.next
        
        #then use the copy from the hashmap to establish a linked list
        #then based on the original use it to update the pointers from the copy
        curr = head 
        while curr:
            copy = temp[curr]
            copy.next = temp[curr.next]
            copy.random = temp[curr.random]
            curr = curr.next
        
        return temp[head]
        #return the copy of the linked list 