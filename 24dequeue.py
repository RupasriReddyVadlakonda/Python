from collections import deque
q = deque()
q.appendleft(10)
q.appendleft(20)
q.append(30)
q.append(40)
print(q)
q.pop()
print(q)
q.popleft()
print(q)


# Double ended queue using class
class Deque:
    def __init__(self,capacity):
        self.front=-1
        self.q=[None]*capacity
        self.rear=-1
        self.capacity=capacity
    def insertleft(self,x):
        if self.rear==self.capacity-1:
            print("Queue is full")
            return
        elif self.front==-1:
            self.front=0
        else:
            self.front-=1
        self.rear+=1
        self.q.insert(0,x)
    def insertright(self,x):
        if self.rear==self.capacity-1:
            print("Queue is full")
            return
        elif self.front==-1:
            self.front+=1
        self.rear+=1
        self.q[self.rear]=x
    def display(self):
        if self.front==-1:
            print("Queue is empty")        
        else:
            print()
            print("Output: ",end="")
            for x in self.q:
                print(x,end=" ")

dq = Deque(5)
dq.insertright(10)
dq.display()
dq.insertright(20)
dq.display()
dq.insertright(30)
dq.display()
dq.insertright(40)
dq.display()
dq.insertright(50)
dq.display()
dq.insertleft(60)
dq.display()

