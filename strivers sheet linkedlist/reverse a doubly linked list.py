class Node:
    def __init__(self,data,next=None,prev=None):
        self.data = data
        self.next = next
        self.prev = prev
def reverselinkedlist(head):
    if head is Node:
        return None
    prev = None
    curr = head
    while curr is not None:
        next = curr.next
        curr.next = prev
        curr.prev = next
        prev = curr
        curr =  next
    
    return prev
        

if __name__=="__main__":
    head = Node(50)
    head.next = Node(60,None,head)
    head.next.next = Node(70,None,head.next)
    
    
    temp = head
    while temp:
        print(temp.data, end="->")
        temp = temp.next
    print("None")

    head = reverselinkedlist(head)

    temp = head
    while temp:
        print(temp.data, end="->")
        temp = temp.next
    print("None")
    
    
        
        