class Node:
    def __init__(self,data,next=None):
        self.data = data
        self.next = next
        
    def reverse(self,head):
        prev = None
        curr = head
        while curr:
            nextNode = curr.next
            curr.next = prev
            prev = curr
            curr = nextNode
        return prev
    def addone(self, head):
        temp = head          # Save the head
        prev = None
        carry = 1

        while head and carry:
            prev = head
            total = head.data + carry
            head.data = total % 10
            carry = total // 10
            head = head.next

        if carry:
            prev.next = Node(carry)

        return temp
        
        
       
if __name__ == "__main__":
    head = Node(9)
    head.next = Node(9)
    head.next.next = Node(9)
    
    temp = head.reverse(head)
    add = head.addone(temp)
    new = head.reverse(add)
    
    while new:
        print(new.data,end="->")
        new = new.next
    print("None")
        
    
    