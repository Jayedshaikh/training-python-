# dictionary >>>>>>

# key value pair >>> growable,allowed size increasing 

# mydict={
#     101:"jayed",
#     102:"granthali",
#     "103": " mayuri",
#     "104":"kumar",
#     101:"sarthak",
#     102 :"prashant"

# }
# print(mydict)
# print(type(mydict))


# with the help og key we have to print value
# a=mydict[102]
# print(a)

# also repalce old values with new values
# mydict[102]='peter'
# print(mydict)

#only return the keys x=0,1,2....
# for x in mydict:
#     print(x)

# print values >>>
# for x in mydict.values():
# #     print(x)

# key and values both prints
# for x,y in mydict.items():
#     print(x,y)


# add new key and value in old dict>>>
# mydict["mibile_no"]=757647494
# print(mydict)

# mydict={
#     101:"jayed",
#     "profeeesional":"developer",
#     "empid": 1001
# }

# mydict.pop(101)
# print(mydict)


# mydict={
#     101:"jayed",
#     "profeeesional":"developer",
#     "empid": 1001
# }
# newdict= mydict.copy()
# print(newdict)

# dict={}
# def isEmpty(d):
#     for i in d:
#         if i =={} :
#             print("empty")
#         else:
#             print(i)

# obj =isEmpty(dict)

#reverse dictionary >>>>
# def revDict(rd):


# linear search>>>>>>>>>>>>>

# def linearsearch(array, target):
#     for i in range(len(array)):
#         if array[i] == target:
#             return i 
#     return -1
    

# array = [1,2,3,4,5,6,7,8,9]
# target = 7

# result=linearsearch(array, target) #fun calling
# if result != -1:
#     print("element found at index no =" , result)
# else:
#     print("element not found")

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# def minmax(array,min,max):
#     for i in range(len(array)):
#         if array[i] < min:
#             min=array[i]
        
#         if array[i]>max:
#             max=array[i]
    
#     return min, max


# array = [5,3,9,2,8]
# min,max=minmax(array)

# minmax(array, min, max)
# print("element max:", max)
# print("element min:", min)

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

# Q. find the majority element (element that appear 
# more than n/2 times)in an array

# logic = use moore voting algo to find the majority of element 
# ex = 3,4,5,3,4,5,4,6,4 o/p = 4



# <<<<<<<<<<<<<<<< file Handling >>>>>>>>>>>>>>>>>

# whenever we have to use data in future then we use the file handling concept
# >>img ,video, audio etc 


# open() >>  F = open(filemame, mode) >> mode - read/write

# f = open("myfile.txt", "r")
# print("name of file :", f.name)
# print("file mode :", f.mode)
# print("readable :", f.readable())
# print("writable :", f.writable())
# print("file closed :", f.closed)
# f.close()
# print("file closed :", f.closed)

# ______________________________________________________________________________
# write operation in file operation
# f = open("myfile.txt","a")
# f.write("\n i am a swe..")
# f.write("\n i am good listner")
# f.write("\n i am also a good in problem solving")
# f.write("\n i am a not happy")
# f.close()
# print("file oprt is done>>")

#___________________________________________________________________________

# insert list into file >>>>>
# for insert the list we need to use f.writelines instead of f.write

# f= open("newfile.txt", "w")
# mylist=["jayed"," ", "naeem"]
# f.writelines(mylist)
# f.close()
# print("file operation is done..")

# _______________________________________________________________________________
# reading data from file >>

# f = open("myfile.txt","r")No
# print(f.read())
# f.close()

#_______________________________________________________________________--

#using with keyword we can close file without using close() fun 

# with open("myfile.txt","w") as f:
#     f.write("amit\n")
#     f.write("sumit\n")
#     f.write("gumit\n")
#     f.write("lumit\n")
#     print("file close: ",f.closed)
# print("file close: ",f.closed)


# image copy in other file
# f1 = open("image.jpg", "rb")
# f2=open("img.jpg","wb")
# data = f1.read()
# f2.write(data)

# import csv
# f = open("student.csv","a",newline="")
# a = csv.writer(f)
# # a.writerow(["studentID","rollNo","naem", "mobileNo"])

# studentID = int(input("enter stud id :"))
# rollNo = int(input("enter stud id :"))
# name = input("enter stud id :")
# mobileNo = int(input("enter stud id :"))
# a.writerow([studentID,rollNo,name, mobileNo])
# print("student record has save...")


# QQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQ
# accept input from user :
# roll no, name , mobileno , p1, p2 , p3 email

# calulate total and persentage

# condition >> if user is passed in all sub so save pass else save fail and passing marks

# import csv
# f = open("studResult.csv","a",newline="")
# a = csv.writer(f)

# rollNo = int(input("enter rollno :"))
# name = input("enter name :")
# mobileNo = int(input("enter mobileno :"))
# p1 = int(input("enter p1 marks :"))
# p2 = int(input("enter p2 marks:"))
# p3 = int(input("enter p3 marks :"))
# email = input("enter email :")

# total = p1+p2+p3
# percentage = total/3.0

# if p1 >35 and p2 >35 and p3 >35 :
#     a.writerow([rollNo,name, mobileNo,p1,p2,p3,email])
#     print("pass")
# else:
#     print("fail")

                    # <<<<<<<<<<<<< QUEUE >>>>>>>>>>>>>>>>>

# import sys
# class Queue:
#     def __init__(self, queueSize):
#         self.queueSize = queueSize
#         self.myQueue =[]

#     def isFull(self):
#         if len(self.myQueue)==self.queueSize:
#             return True
#         else :
#             return False
        
#     def isEmpty(self):
#         if len(self.myQueue)==[]:
#             return True
#         else :
#             return False

#     def enQueue(self, value):
#         if self.isFull():
#             print("Queue is full")
#         else:
#             self.myQueue.append(value)

#     def display(self):
#         if self.isEmpty():
#             print("queue is full")
#         else:
#             print(self.myQueue)

#     def deQueue(self):
#         if self.isEmpty():
#             print("queuw is empty..")
#         else:
#             print(self.myQueue.pop(0))
            
#     def forntPeek(self):
#         if self.isEmpty():
#             print("queue is empty..")
#         else:
#             print(self.myQueue[0])    

#     def deleteQue(self):
#         self.myQueue= []


# size = int(input("enter the size of queue :"))
# queObj = Queue(size)

# while True:
#     print("1, enQueue")
#     print("2, display")
#     print("3, deQueue")
#     print("4, forntPeek")
#     print("5, Delete Queue")
#     print("6, Exit")
#     choice = int(input("enter choice"))
#     if choice == 1:
#         value =int(input("enter value to insert in queue :"))
#         queObj.enQueue(value)
     
#     elif choice ==2 :
#         queObj.display()
    
#     elif choice==3 :
#         queObj.deQueue()
    
#     elif choice == 4:
#         queObj.forntPeek()
    
#     elif choice == 5:
#         queObj.deleteQue()

#     elif choice == 6:
#         sys.exit()

    