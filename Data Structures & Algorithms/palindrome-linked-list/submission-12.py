# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        if head == None:
            return True
        mid = head
        two = head
        while mid.next != None and two and two.next != None:
            mid = mid.next
            two = two.next.next
        
        prev = None
        while mid != None:
            temp = mid.next
            mid.next = prev
            prev = mid
            mid = temp
        curr =head
        while curr != None and prev != None:
            if curr.val != prev.val:
                return False
            curr = curr.next
            prev = prev.next
        return True

        