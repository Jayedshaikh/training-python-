# import sys

# def add():
#     a=int(input("enter value of a:"))
#     b=int(input("enter value of b:"))
#     print(a+b)

# def sub():
#     a=int(input("enter value of a:"))
#     b=int(input("enter value of b:"))
#     print(a-b)

# def div():
#     a=int(input("enter value of a:"))
#     b=int(input("enter value of b:"))
#     print(a/b)

# def mul():
#     a=int(input("enter value of a:"))
#     b=int(input("enter value of b:"))
#     print(a*b)

# while True:
#     print("1,Add")
#     print("2,sub")
#     print("3,div")
#     print("4,mul")
#     print("5,exit")

#     choice = int(input("enter your choice :"))
#     if choice == 1:
#         add()#calling function
#     elif choice == 2:
#         sub()
#     elif choice == 3:
#         div()
#     elif choice == 4:
#         mul()
#     elif choice == 5:
#         sys.exit()
#***************************************************************************

#stack implementation with size limit
# import sys

# class Stack:
#     def __init__(self, stackSize):
#        self.stackSize = stackSize
#        self.myStack=[] #list represent stack
#        print("stack has created")

#     def isFull(self):
#         if len(self.myStack)== self.stackSize :
#             return True
#         else:
#             return False

#     def isEmpty(self):
#         if self.myStack ==[]:
#             return True
#         else:
#             return False

#     def Push(self, value):
#         if self.isFull():
#             print("stack is full...")
#         else:
#             self.myStack.append(value)

#     def display(self):
#         if self.isEmpty():
#             print("stack is empty...")
#         else:
#             print("this is the final stack :",self.myStack)

#     def pop(self):
#         if self.isEmpty():
#             print("stack is empty..")
#         else:
#             print(self.myStack.pop()) # self.myStack[-1]

#     def peek(self):
#         if self.isEmpty():
#             print("stack is empty...")
#         else:
#             print(self.myStack[-1])

#     def deleteStack(self):
#         self.myStack= None


# size = int(input("enter the size of stack :"))
# obj = Stack(size)
# while True:
    
#     print("1. Push")
#     print("2. Display")
#     print("3. pop")
#     print("4. peek")
#     print("5. delete stack")
#     print("6. exit")

#     choice = int(input("enter your choice"))

#     if choice == 1:
#         value = int(input("enter value to push in stack"))
#         obj.Push(value)
#     elif choice == 2:
#         obj.display()
#     elif choice == 3:
#         obj.pop()
#     elif choice == 4:
#         obj.peek()
#     elif choice == 5:
#         obj.deleteStack()
#     elif choice == 6:
#         sys.exit()
    
# *****************************************************************************

# print('jayedshaikh07'.isalnum())
# print('jayedshaikh'.isalpha())
# print('777f'.isdigit())
# print('dfsdssd'.islower())
# print(''.islower())



