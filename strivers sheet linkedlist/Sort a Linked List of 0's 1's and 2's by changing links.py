class Node:
    def __init__(self,data,next = None):
        self.data = data
        self.next = next
class Solution():
    def sortlist(self,head):
        if head is None or head.next is None:
            return head
        prev = head
        slow,fast = head,head
        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next
        prev.next = None
        left = self.sortlist(head)
        right = self.sortlist(slow)
        return self.mergelist(left,right)
    def mergelist(self,l1,l2):
        dummy = Node(0)
        curr = dummy
        while l1 and l2:
            if l1.data<l2.data:
                curr.next = l1
                l1 = l1.next
            else:
                curr.next = l2
                l2 = l2.next
            curr = curr.next
        if l1:
            curr.next=l1
        if l2:
            curr.next = l2
        return dummy.next
if __name__ == "__main__":
    s = Solution()
    head = Node(0)
    head.next = Node(1)
    head.next.next = Node(2)
    head.next.next.next = Node(1)
    head.next.next.next.next = Node(0)
    temp = s.sortlist(head)
    while temp:
        print(temp.data,end="-->")
        temp = temp.next
    print("None")