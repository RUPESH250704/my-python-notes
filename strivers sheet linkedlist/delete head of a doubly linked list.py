class Node:
    def __init__(self,data,next=None,prev=None):
        self.data = data
        self.next = next
        self.prev = prev
def insertatstart(head,data):
    newnode = Node(data)
    head.prev = newnode
    newnode.next = head
    return newnode

def deletehead(head):
    temp = head.next
    temp.prev = None
    return temp       

if __name__=="__main__":
    head = Node(50)
    head.next = Node(60,None,head)
    head.next.next = Node(70,None,head.next)
    head = insertatstart(head,40)
    
    print("deleting head")
    head = deletehead(head)
    while head:
        print(head.data,end ="->")
        head = head.next
    print(None)
    
        