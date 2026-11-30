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
        second  = prev
        while second:
            tmp1 = curr.next
            tmp2 = second.next
            curr.next = second
            second.next = tmp1
            curr = tmp1
            second = tmp2
        









