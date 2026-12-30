# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def middleNode(self, head):
        fast , slow = head, head#fast and slow initial poistion
        while fast and fast.next!=None :
            fast=fast.next.next#fast pointer 
            slow=slow.next#slow pointer 
        return slow

        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        