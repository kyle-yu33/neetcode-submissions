# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        ctr1, ctr2 = 0, 0
        curr, curr2 = l1, l2

        while curr:
            ctr1 += 1
            curr = curr.next

        while curr2:
            ctr2 += 1
            curr2 = curr2.next
        
        if ctr2 > ctr1:
            l1, l2 = l2, l1
            ctr1, ctr2 = ctr2, ctr1
        
        a, b, res = [0] * ctr1, [0] * ctr1, [0] * (ctr1 + 1)
        curr, curr2 = l1, l2

        for n in range(ctr1):
            a[n] = curr.val
            curr = curr.next
            if curr2:  # shorter list stays padded with 0s
                b[n] = curr2.val
                curr2 = curr2.next
        
        carry = 0
        for n in range(ctr1):
            total = a[n] + b[n] + carry
            res[n] = total % 10
            carry = total // 10
        res[ctr1] = carry
            
        if carry == 0:
            res.pop()  # drop the unused slot

        head = None
        for val in reversed(res):  # build from tail to head
            head = ListNode(val, head)
        return head
        

        