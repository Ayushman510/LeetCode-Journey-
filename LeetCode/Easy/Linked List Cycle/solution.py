# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None
class Solution(object):
    def hasCycle(self, head):
        fast=head
        slow=head
        while fast!=None and fast.next!=None:
            #check if ele and next ele exist and we dont operate on an empty list 
            fast=fast.next.next #fast pointer 
            slow=slow.next #slow pointer 
            #loop does nt terminate so we have to put the if condition inside the loop 
            if fast==slow:#if fast and slow are same-it found a loop 
                return True
        return False
        