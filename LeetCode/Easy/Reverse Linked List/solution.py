# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseList(self, head):
        curr= head #inital start point 
        prev=None 
        while curr!= None:
            next= curr.next #next element to current
            curr.next=prev #the address of the current is reversed to previous node
            prev=curr #the previous node is updated to current node
            curr=next #and the current node is moved to the next node
        return prev #after the while loop the prev becomes the head of the ll

        