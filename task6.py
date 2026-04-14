class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None

    def position_insert(self, data, pos):
        new_node = Node(data)
        if pos == 0:
            new_node.next = self.head
            self.head = new_node
            return
        current = self.head
        for i in range(pos - 1):
            if current is None: break
            current = current.next
        if current is None:
            print("Impossible")
        else:
            new_node.next = current.next
            current.next = new_node
    def print_list(self):
        current = self.head
        while current is not None:
            print(current.data)
            current = current.next
        print("The end")

llist = LinkedList()
llist.head = Node(1)
llist.head.next = Node(2)
llist.head.next.next = Node(4)
llist.print_list()
llist.position_insert(3, 2)
llist.print_list()