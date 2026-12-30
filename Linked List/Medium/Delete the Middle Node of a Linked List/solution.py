# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteMiddle(self, head):
        curr=fast=head
        prev=None
        if head.next==None:#edge case should always be considered 
            return None

        while fast and fast.next:
            #this statement is same as [while fast!=None and fast.next!=None]
            fast=fast.next.next
            prev=curr
            curr=curr.next#order of execution of the updation statements is important  
            #no need for an if statement as the loop eventually reaches the end 
        prev.next=curr.next #deleting the element by chnaging the addresses 
        return head
        