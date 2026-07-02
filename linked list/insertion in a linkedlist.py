class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
    
def insertatstart(head,x):
        newnode = Node(x)
        newnode.next = head
        return newnode

def insertatend(head,x):
        newnode = Node(9)
        if head.next is None:
            return newnode
    
        temp = head
        while temp.next is not None:
            temp = temp.next
    
        temp.next = newnode
        return head
   
def printlinkedlist(head):
        temp = head
        while temp is not None:
            print(temp.data,end="-->")
            temp= temp.next
        print("None")

if __name__ == "__main__":
    head = Node(10)
    head.next = Node(20)
    head.next.next= Node(30)
    head.next.next.next = Node(40)
    
    x=1
    head = insertatstart(head,x)
    printlinkedlist(head)
    
    y = 9
    head = insertatend(head,y)
    printlinkedlist(head)
