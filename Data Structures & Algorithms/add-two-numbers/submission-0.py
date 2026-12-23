# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        current = dummy
        carry = 0

        # Continue while there are digits left in l1, l2, or a remaining carry
        while l1 or l2 or carry:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            # Calculate sum and new carry
            total = val1 + val2 + carry
            carry = total // 10
            current.next = ListNode(total % 10)
            
            # Advance pointers
            current = current.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None

        return dummy.next

# --- Helper functions for local testing ---
def create_linked_list(nums):
    dummy = ListNode(0)
    curr = dummy
    for num in nums:
        curr.next = ListNode(num)
        curr = curr.next
    return dummy.next

def print_linked_list(node):
    result = []
    while node:
        result.append(str(node.val))
        node = node.next
    print(" -> ".join(result))

# Example Test: 321 (1 -> 2 -> 3) + 654 (4 -> 5 -> 6) = 975 (5 -> 7 -> 9)
if __name__ == "__main__":
    l1 = create_linked_list([1, 2, 3])
    l2 = create_linked_list([4, 5, 6])
    
    sol = Solution()
    result = sol.addTwoNumbers(l1, l2)
    print_linked_list(result)  # Output: 5 -> 7 -> 9
