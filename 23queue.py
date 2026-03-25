# Queue: It is a linear data structure that follows the First In First Out (FIFO) principle.
# Web application, Gaming, Recurrsion, etc
# Problems that would be asked in interviwes - Maze problem, Gaming, Sudoko, N_Queens

    
Q = []
Q.append(10)
Q.append(20)
Q.append(30)
Q.append(40)    
for x in Q:
    print(x,end=" ")
print()
Q.pop(0)
for x in Q:
    print(x,end=" ")
print()
print(Q[0])
print(Q[-1])
print(len(Q))

from collections import deque
Q = deque()
Q.append(10)
Q.append(20)
Q.append(30)
Q.append(40)
print(Q)
Q.popleft()
print(Q)
print(Q[0])
print(Q[-1])
print(len(Q))

# Queue using class
class Queue:
    def __init__(self,value):
        self.capacity = value
        self.queue = [None]*self.capacity
        self.front=-1
        self.rear=-1
    def Enqueue(self,value):
        if self.rear==self.capacity-1:
            print("Queue is full")
            return 
        if self.front==-1:
            self.front+=1
        self.rear+=1
        self.q[self.rear]=value
    def Enqueue(self):
        if self.front==-1:
            print("Queue is empty")
        else:
            print(f"{self.q[self.front]} popped out")
            self.q[self.front]=None
            self.front+=1
    def display(self):
        if self.front<self.capacity-1:
            print(*self.q)
        else:
            print("Queue is empty")
Q = Queue(S)
Q.display()
Q.Enqueue(10)
Q.Enqueue(20)
Q.Enqueue(30)
Q.Enqueue(40)
Q.Enqueue(50)
Q.Enqueue(60)

