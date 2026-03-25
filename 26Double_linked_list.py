# Double Linked List
class Node:
    def __init__(self,v):
        self.value=v
        self.next=None
        self.prev=None 
class DLL:
    def __init__(self):
        self.head=None
        self.tail=None
    def insertfirst(self,x):
        newnode=Node(x)
        if self.head is None:
            self.head=self.tail=newnode
            return
        self.head.prev=newnode
        newnode.next=self.head
        self.head=newnode
    def deletefirst(self):
        if self.head is None:
            print("linked list is empty")
            return
        if self.head==self.tail:
            self.head=self.tail=None
        else:
            self.head=self.head.next
            self.head.prev.next=None
            self.head.prev=None
    def display(self):
        if self.head is None:
            print("Linked List is empty")
            return 
        temp=self.head
        while temp:
            print(temp.value,end="->")
            temp = temp.next
        print(None)
    def insertlast(self,x):
        newnode=Node(x)
        if self.head is None:
            self.head = self.tail=newnode
            return
        self.tail.next = newnode
        newnode.prev=self.tail
        self.tail=newnode
    def deletelast(self):
        if self.head is None:
            print("Linked list is empty")
            return 
        if self.head==self.tail:
            self.head=self.tail=None
        else:
            self.tail=self.tail.prev
            self.tail.next.prev=None
            self.tail.next=None


l = DLL()
l.insertfirst(10)
l.insertfirst(20)
l.insertfirst(30)
l.display()
l.deletelast()
l.display()
l.deletefirst()
l.display()
l.insertlast(100)
l.display()


            
