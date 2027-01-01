class Solution(object):
    def removeNthFromEnd(self, head, n):
        dummy = ListNode(0)
        dummy.next=head
        curr=dummy#dummy for if the head node is to be deleted 
        prev=dummy
        if curr.next==None:
            return None
        for i in range(n):#let the pointer reach n nodes infront of the start 
            curr=curr.next
        while curr.next != None:
            curr=curr.next#now when both the pointers move at the same time,the ahead pointer will reach None before 
            prev=prev.next#and stop the behind pointer just before the deleting point
            
        prev.next=prev.next.next#update the addresses of the nodes 
        return dummy.next
