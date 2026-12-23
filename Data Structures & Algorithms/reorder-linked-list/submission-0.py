# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        curr = lead = head 
        mp, ctr = {}, 0
        while curr:
            mp[ctr] = curr
            ctr += 1
            curr=curr.next
        
        ctr -= 1
        for n in range((ctr+1)//2):
            lead.next=mp[ctr-n]
            lead.next.next=mp[n+1]
            lead=lead.next.next

        lead.next=None            
