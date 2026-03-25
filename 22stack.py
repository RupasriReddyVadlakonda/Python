# Follows last in first out - Stack
# we can use double ended queue to implement stack
# Stack is a linear data structure which follows LIFO principle 
# Web application, Gaming, Recurrsion, etc
# Problems that would be asked in interviwes - Maze problem, Gaming, Sudoko, N_Queens

# Stack using list
'''stack = []
stack.append(10)
stack.append(20)
stack.append(30)
stack.append(40)
for x in stack[::-1]:
    print(x,end=" ")
print()

stack.pop()  # removes the last element
for x in stack[::-1]:
    print(x,end=" ")
print()
print(stack[-1])

# stack using class
class Stack:
    def __init__(self):
        self.stack = []
    
    def push(self,n):
        self.stack.append(n)
        print(f"{n} is pushed to stack")
    
    def pop(self):
        if self.isempty():
            print("Stack is empty")
        else:
            print(f"{self.stack.pop()} is popped from stack")

def isempty(self):
    return len(self.stack)==0

def peek(self):
    if not self.isempty():
        print(self.stack[-1])
    else:
        print("Stack is empty")

def display(self):
    if self.isempty():
        print("Stack is empty")
    else:
        print("Stack elements: ")
        for x in self.stack[::-1]:
            print(x)

def size(self):
    return len(self.stack)

s = Stack()
s.push(10)
s.push(20)
s.push(30)
s.push(40)
s.display()
s.pop()
s.peek()
s.display()
print(s.size())
print(s.isempty())'''

# write a program to reverse a string using stack
def reverse(s):
    stack = []
    for x in s:
        stack.append(x)
    rev = ""
    for x in stack[::-1]:
        rev += x
    print(f"Reversed string: {rev}")
s = input("Enter a string: ")
reverse(s)


'''# take input and check if the parentheses are balanced or not in easy way
def valid(S):
    stack = Stack()
    for char in S:
        if char == '(' or char == '{' or char == '[':
            stack.push(char)
        else:
            if stack.isempty():
                return "Invalid"
            else:
                stack.pop()
    if stack.isempty():
        return "Valid"
    else:
        return "Invalid"
    
S = input("Enter a string of parentheses: ")
print(valid(S))'''


def valid(S):
    temp=0
    for char in S:
        if char == '(':
            temp+=1
        elif char == ')':
            temp-=1
        if temp<0:
            return "Invalid"
    if temp==0:
        return "Valid"
    else:
        return "Invalid"
S = input("Enter a string of Parentheses: ")
print(valid(S))
# input : ({[]}) vaalid
# input : ({[}) invalid




# Write a program for above 
def valid(S):
    stack = Stack()
    d = {')':'(', '}':'{', ']':'['}
    for char in S:
        if char in d:
            if stack.isempty() or stack.peek() != d[char]:
                return "Invalid"
            else:
                stack.pop()
        else:
            stack.push(char)
    if stack.isempty():
        return "Valid"
    else:
        return "Invalid"
S = input("Enter a string of Parentheses: ")
print(valid(S))


