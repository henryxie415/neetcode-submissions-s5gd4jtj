# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        temp = []

        curr = head

        while curr:
            temp.append(curr.val)
            curr = curr.next

        index = len(temp) - n
        temp.pop(index)

        dummy = ListNode()
        curr = dummy

        for num in temp:
            curr.next = ListNode(num)
            curr = curr.next

        
        return dummy.next