class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1, l2):
        dummy = ListNode(0)
        current = dummy
        carry = 0

        while l1 or l2 or carry:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0
            total = val1 + val2 + carry

            carry = total // 10
            digit = total % 10

            current.next = ListNode(digit)
            current = current.next

            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        return dummy.next


def build_linked_list(digits):
    dummy = ListNode()
    current = dummy
    for digit in digits:
        current.next = ListNode(digit)
        current = current.next
    return dummy.next


def linked_list_to_list(node):
    digits = []
    while node:
        digits.append(node.val)
        node = node.next
    return digits


first_number = build_linked_list([2, 4, 3])
second_number = build_linked_list([5, 6, 4])
result = Solution().addTwoNumbers(first_number, second_number)

print(linked_list_to_list(result))