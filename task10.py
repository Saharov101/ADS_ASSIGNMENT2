class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def sort_insetion(self):
        sorted_list = None
        current = self.head
        while current:
            next_node = current.next
            sorted_list = self.sorted_insert(sorted_list, current)
            current = next_node
        self.head = sorted_list

    def sorted_insert(self, head_ref, new_node):
        if not head_ref or head_ref.data >= new_node.data:
            new_node.next = head_ref
            return new_node
        else:
            current = head_ref
            while current.next and current.next.data < new_node.data:
                current = current.next
            new_node.next = current.next
            current.next = new_node
            return head_ref

    def print_list(self):
        current = self.head
        while current is not None:
            print(current.data)
            current = current.next
        print("The end")

llist = LinkedList()

llist.head = Node(3)
llist.head.next = Node(1)
llist.head.next.next = Node(2)
llist.print_list()

llist.sort_insetion()
llist.print_list()
