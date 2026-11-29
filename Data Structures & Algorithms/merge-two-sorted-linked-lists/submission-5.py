# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        #create a new ListNode and one to display the result
        dummy = ListNode()
        curr = dummy


        while list1 and list2:
            #points to whichever one doesnt matter

            if list2.val < list1.val:
                curr.next = list2
                list2 = list2.next
            else:
                curr.next = list1
                list1 = list1.next
            curr = curr.next
            
        #at the end 
        if list1:
            curr.next = list1
        else:
            curr.next = list2
        return dummy.next
            