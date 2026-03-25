# Single Linked List
class Node:
        def __init__(self,v):
        self.value=v
        self.next=None
class SLL:
    def __init__(self):
        self.head=None
    def insert(self,v):
        newnode=Node(v)
        if self.head is None:
            self.head=newnode
        else:
            temp=self.head
            while temp.next is not None:
                temp=temp.next
            temp.next=newnode
    def delete(self):
        if self.head is None:
            print("List is empty")
            return
        if self.head.next is None:
            self.head = None
            return
        temp=self.head
        while temp.next.next is not None:
            temp=temp.next
        temp.next=None
    def display(self):
        if self.head is None:
            print("List is empty")
            return 
        temp=self.head
        print("output:",end="")
        while temp:
            print(temp.value,end="->")
            temp=temp.next
        print("None")
            
l=SLL()
l.insert(20)
l.insert(30)
l.insert(50)
l.display()
l.delete()
l.display()