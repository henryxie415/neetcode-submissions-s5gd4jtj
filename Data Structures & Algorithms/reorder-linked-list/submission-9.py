# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #find the half node 
        slow = head 
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        middle = slow.next 

            
        #cut the list to make it half 
        slow.next = None 
        #from the half reorder the list
        prev = None 
        while middle:
            temp = middle.next
            middle.next = prev
            prev = middle
            middle = temp
        #merge the two lists together
        curr = head 

        while prev:
            tmp1 = curr.next
            tmp2 = prev.next
            curr.next = prev
            prev.next = tmp1
            curr = tmp1
            prev = tmp2
        









