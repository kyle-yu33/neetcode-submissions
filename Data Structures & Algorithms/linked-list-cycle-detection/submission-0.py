# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        curr = head
        ctr=0

        while curr: 
            if hasattr(curr, "index"):
                return True
            curr.index=ctr
            curr=curr.next
            ctr+=1 
        return False