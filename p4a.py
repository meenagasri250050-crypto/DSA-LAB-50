class node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LL:
    def __init__(self):
        self.head = None

    def display(self):
        temp = self.head

        if self.head is None:
            print("List is empty")
            return

        while temp:
            print(temp.data, "--->", end="")
            temp = temp.next
        print("None")

    def insert_begining(self, data):
        nb = node(data)
        nb.next = self.head
        self.head = nb

    def insert_end(self, data):
        ne = node(data)

        if self.head is None:
            self.head = ne
            return

        temp = self.head

        while temp.next:
            temp = temp.next

        temp.next = ne

    def insert_position(self, pos, data):
        np = node(data)

        if pos == 1:
            np.next = self.head
            self.head = np
            return

        temp = self.head

        for i in range(pos - 2):
            temp = temp.next

        np.next = temp.next
        temp.next = np

    def delete_beginning(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head
        self.head = temp.next
        temp.next = None

    def delete_end(self):
        if self.head is None:
            print("List is empty")
            return

        if self.head.next is None:
            self.head = None
            return

        prev = self.head
        temp = self.head.next

        while temp.next is not None:
            prev = temp
            temp = temp.next

        prev.next = None

    def delete_position(self, pos):
        if self.head is None:
            print("List is empty")
            return

        if pos == 1:
            self.head = self.head.next
            return

        prev = self.head
        temp = self.head.next

        for i in range(pos - 2):
            prev = temp
            temp = temp.next

        prev.next = temp.next


obj = LL()

n1 = node(10)
obj.head = n1

n2 = node(20)
n1.next = n2

n3 = node(30)
n2.next = n3

print("Display the created list...")
obj.display()

obj.insert_begining(5)
print("After inserting 5 at the beginning...")
obj.display()

obj.insert_end(40)
print("After inserting 40 at the end...")
obj.display()

obj.insert_position(3, 25)
print("After inserting 25 at position 3...")
obj.display()

obj.delete_beginning()
print("After deleting the first node 5...")
obj.display()

obj.delete_end()
print("After deleting the last node 40...")
obj.display()

obj.delete_position(2)
print("After deleting node 25...")
obj.display()
