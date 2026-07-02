class Node:
    def __init__(self,data,next=None):
        self.data = data
        self.next = next
        
def insertatstart(head,data):
    newnode = Node(data)
    newnode.next = head 
    return newnode

        
if __name__ == "__main__":
    head = Node(30)
    head.next = Node(40)
    print(head.data)
    head = insertatstart(head,20)
    print(head.data)
    
    