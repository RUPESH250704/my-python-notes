class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

first = Node(10)
second = Node(2)
third = Node(34)
fourth = Node(12)

head = first
first.next = second
second.next = third
third.next = fourth

while head is not None:
    print(head.data,end='->')
    head = head.next
print("None")
#traversing through iteration

def linkedlisttraverse(self):
    head = first
    while head is not None:
        print(head.data,end='-->')
        head = head.next
    print(None)


 