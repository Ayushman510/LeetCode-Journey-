# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def detectCycle(self, head):
        fast=slow=head
        while fast!=None and fast.next!=None:
            fast=fast.next.next
            slow=slow.next
            #same as leetcode 144

            if fast==slow:#meeting point of the two pointers i.e. loop exist 

                slow= head #slow goes to the start - fast stays at the meeeting point 
                while slow!=fast:#now slow and fast are different and move one node at a time 
                    slow=slow.next
                    fast=fast.next 
                    #the loop will terminate when both fast and slow are at the same position i.e. the entry point 
                return slow
        return None

        