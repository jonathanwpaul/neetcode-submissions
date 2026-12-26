# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        A, B = list1, list2
        if not list1:
            return B
        if not list2:
            return A
            
        head = None
        while A and B:
            if A.val <= B.val:
                if not head: head = A
                while A.next and A.next.val <= B.val:
                    A = A.next
                
                tmp = A.next
                A.next = B
                A = tmp
            else:
                if not head: head = B
                while B.next and B.next.val <= A.val:
                    B = B.next

                tmp = B.next
                B.next = A
                B = tmp
        
        return head