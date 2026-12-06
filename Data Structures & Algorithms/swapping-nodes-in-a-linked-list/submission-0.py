# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # count k from beginnign, and total - k + 1 for count from end

        temp = head
        count = 1
        while temp.next:
            temp = temp.next
            count += 1
        
        secondIndex = count - k + 1

        firstNode = head
        pos = 1
        while pos < k:
            firstNode = firstNode.next
            pos += 1
        
        secondNode = head
        pos = 1
        while pos < secondIndex:
            secondNode = secondNode.next
            pos += 1

        tempval = firstNode.val
        firstNode.val = secondNode.val
        secondNode.val = tempval

        return head

