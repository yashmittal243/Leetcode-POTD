import heapq


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        heap: list[tuple[int, int, ListNode]] = []

        for idx, head in enumerate(lists):
            if head is not None:
                heapq.heappush(heap, (head.val, idx, head))

        dummy = ListNode(0)
        curr = dummy
        tie_breaker = len(lists)

        while heap:
            _, _, node = heapq.heappop(heap)
            curr.next = node
            curr = curr.next

            if node.next is not None:
                tie_breaker += 1
                heapq.heappush(heap, (node.next.val, tie_breaker, node.next))

        return dummy.next