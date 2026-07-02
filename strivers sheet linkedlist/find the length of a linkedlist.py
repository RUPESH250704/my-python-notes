class Node:
    def __init__(self,data,next=None):
        self.data = data
        self.next = next
        
def insertatstart(head,data):
    newnode = Node(data)
    newnode.next = head 
    return newnode

def deletelastnode(head):
    start = head
    temp = head
    while head.next:
        temp = head
        head = head.next
    temp.next = None
    return start
        
if __name__ == "__main__":
    head = Node(30)
    head.next = Node(40)
    head.next.next = Node(50)
    count = 0
    while head:
        count+=1
        head = head.next
    print(count)
    
    