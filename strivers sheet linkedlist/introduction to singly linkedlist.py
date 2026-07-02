class Node:
    def __init__(self,data,next=None):
        self.data = data
        self.next = next

if __name__ == "__main__":
    head = Node(30)
    head.next = Node(40)
    print(head.data)