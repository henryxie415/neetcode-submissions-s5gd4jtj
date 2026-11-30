
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        #two pointers
        dummy = ListNode(0,head)
        slow = dummy
        fast = head

        #have the fast go to the index 
        #have the slow go to the number before the index 
        while n > 0:
            fast = fast.next
            n -= 1

        while fast:
            slow = slow.next
            fast = fast.next

        slow.next = slow.next.next

        return dummy.next


        #go through the linked list 
        #based on n, remove node from end of the list

        #how do we traverse with the number n 

        #deletion part is when you have current node equal to the next next node 
        #return the modified linked list 


