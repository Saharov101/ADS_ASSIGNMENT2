class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    def remove_value(self, value):
        current = self.head
        if current and current.data == value:
            self.head = current.next
            return

        prev = None
        while current and current.data != value:
            prev = current
            current = current.next

        if current:
            prev.next = current.next

    def print_list(self):
        current = self.head
        while current is not None:
            print(current.data)
            current = current.next
        print("The end")

llist = LinkedList()
llist.head = Node(1)
llist.head.next = Node(2)
llist.head.next.next = Node(3)
llist.print_list()
llist.remove_value(2)
llist.print_list()