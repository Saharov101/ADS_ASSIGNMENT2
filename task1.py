class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def add_begin(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

llist = LinkedList()
llist.add_begin(1)
llist.add_begin(2)