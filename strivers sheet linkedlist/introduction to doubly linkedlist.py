class Node:
    def __init__(self,data,next=None,prev=None):
        self.data = data
        self.next = next
        self.prev = prev
        

if __name__=="__main__":
    head = Node(50)
    head.next = Node(60,None,head)
    head.next.next = Node(70,None,head.next)
    print(head.data)
    print(head.next.data)
    print(head.next.prev.data)
        
        