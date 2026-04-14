class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def print_list(self):
        current = self.head
        while current is not None:
            print(current.data)
            current = current.next
        print("The end")

def combine(l1, l2):
    if not l1.head: return l2

    current = l1.head
    while current.next:
        current = current.next
    current.next = l2.head
    return l1

l1 = LinkedList()
l1.head = Node(1)
l1.head.next = Node(2)

l2 = LinkedList()
l2.head = Node(3)
l2.head.next = Node(4)

comb = combine(l1, l2)
comb.print_list()