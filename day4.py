# mylist =["prashant", "Ashish", "komal", "ankush", "Ashish", 69.10, "sarthak"]
# print(mylist)

#how to change the index value
# mylist[2]="naeem"
# print(mylist)

# access elements of list
# if "jash" in mylist:
#     print("present")
# else:
#     print("absent")

#(append) element in list
# mylist.append('jayed')
# mylist.append('lexman')
# print(mylist)

# insert element in list
# mylist.insert(1,'mayuri')
# print(mylist)

# # remove element from list
# mylist.remove("komal")
# print(mylist)

#cloning..
# newlist =mylist.copy()
# print(newlist)

# mylist =[["jayed", "shaikh"], ["8.13"],[413704,"yyy"]]
# print("example of multidimentional list")
# print(mylist)
# # print(mylist[row][col])
# print(mylist[0][0])
# print(mylist[0][1])
# print(mylist[1][0])
# print(mylist[2][0])
# print(mylist[2][1])

# list1= ["jayed","shaikh"]
# print(list1*2)

# list2=[565.2,52,55, 'shaikh']
# # del list2
# # print(list2)

# list2.clear()
# print(list2)

# ***************************************************
# type casting

# name ="jayed"
# print(name)
# myname=list(name)
# print(myname)
#output :['j', 'a', 'y', 'e', 'd']

#remove>>>>
# mylist=[34,56,76,33]
# mylist.reverse()
# print(mylist)
# o/p :[33, 76, 56, 34]



# mylist=[23,45,23,54,24]
# mylist.sort()
# print(mylist)

# o/p: mylist.sort()>>>>[23, 23, 24, 45, 54]

# o/p: mylist.sort(reverse=True)>>>>[54, 45, 24, 23, 23]

# list alicing >>>>>>>>

# mylist=[34,54,65,33]
# newlist=mylist
# print(id(mylist))
# print(id(newlist))

# mylist[0]="jayed"
# print(mylist)
# print(newlist)

# **************************************************
# membership oprator >> 1. in , 2. not in >>> give us true and false value

# name ="help4code"
# print("h" in name)
# print("z" not in name)
# n = input("enter num :")
# for i in range(1,11):#(start >> stop >> increment)
#     print(i*n)

# for i in range(1,11):
#     print( i*2,"  ", i*3,"  ", i*4,"  ", i*5,"  ",i*6,"  ", i*7,"  ",i*8, "  ",i*9, "  ",i*10)
#     # print(i*11, i*12, i*13, i*14,i*15, i*16,i*17, i*18, i*19, i*20)
# print(" ")
# print(" ------------------------------------------------------------------")
# print(" ")
# for j in range(1,11):
#     # print( i*2,"  ", i*3,"  ", i*4,"  ", i*5,"  ",i*6,"  ", i*7,"  ",i*8, "  ",i*9, "  ",i*10)
#     print(j*11,"  ", j*12,"  ",j*13,"  ", j*14,"  ",j*15, "  ",j*16,"  ",j*17,"  ", j*18, "  ",j*19,"  ", j*20)


# mylist=[10,20,30,40,50]

# for i in mylist:
#     print(i)


# list=[1,2,3,4,5,6,7,8,9,10]
# sum =0
# for x in list:
#     sum=sum+x

# print(sum)


# 3 type of statemnet conditional, looping ,


# mycart=[10,20,200,300,700,800, 50]
# for i in mycart:
#     if  i>400:
#         print("this my cart :", i)
#         break
#     print(i)




# count =0
# for i in range(9):
#     if i%2 ==0:
#         print(i)
#     else:
#         print(i)
#         count+=1
# print("count:", count)



# rollno = [3,5,7,1,11,4,5,2]
# for x in rollno:
#     if x==2 or x==4 or x==6 or x==8 or x==10:
#         print("even no is found ", x)
#         break


    
# day = input("enter a day :")
# if day =="sunday" or day=="saturday":
#     print("weekend")
# elif day=="monday" or day=="tuesday" or day=="wednesday" or day=="thrusday" or day=="friday" :
#     print("working days...")
# else:
#     print(" invalid input..")


# ********rev no without using lopps
# num =123
# a = num%10 #a=3
# num =num//10 #num = 12
# b=num%10 #b=2
# c =num//10 # num=1
# rev =a*100 + b*10 + c*1
# print(rev)

# num =1234567
# a = num%100
# num =num//100
# print(num)


# remaining to solve>>>>>>>>>>


# amount = int(input("enter amount :"))
# print("100 notes :", amount//100)
# print("50 notes :", (amount%100)//50)
# print("20 notes :", ((amount%100)%50)//20)
# print("10 notes :",(( (amount%100)%50)%20)//10)
# print("5 notes :", ((((amount%100)%50)%20)%10)//5)
# print("2 notes :", (((((amount%100)%50)%20)%10)%5)//2)
# print("1 notes :", ((((((amount%100)%50)%20)%10)%5)%2)//1)




# Q. wap to accept 3 ages and check a max age and print 


# age1= int(input("enter 1 age :"))
# age2= int(input("enter 2 age :"))
# age3= int(input("enter 3 age :"))

# if age1 > age2 :
#     if age1 > age3:
#         print("age1 is greater")
#     else:
#         print(" age3 is greater")
# else:
#     if age2 > age3:
#         print("age2 is greater")
#     else:
#         print(" age3 is greater")

# *****************************************************
#  Q .wap to accept ant one char and cehck the entered char is upper case ,
# lower case ,digit ,special symbol or print msg with respect to the entered



# >>> without ascii val >>>
# char = input("enter a char :")
# if len(char)!=1:
#     print(" please enter only one char")
# elif char.isupper():
#     print(" char is in upper case")
# elif char.islower():
#     print(" char is in lower case")
# elif char.isdigit():
#     print(" char is in digit ")
# else:
#     print(" char is symbol")


# ord used to typecasting char,synbol into ascii val 
# because python not directly support ascii val

# char = ord(input("enter a char :"))
# if char>=65 and char<91:
#     print("char is in upper case")
# elif char>=97 and char<=122:
#     print("char is lower case")
# elif char>=48 and char<=57:
#     print("char is digit")
# else:
#     print(" char is symbol")


# username = input("enter username:")
# password = input("enter password")

# if username == password:
#     print("login successfull..")
# else:
#     password = input("enter password")
#     if username == password:
#         print("login successfull..")
#     else:
#         password = input("enter password")

# ___________________________________________________________________

# find() >> find function return the index of string if 
# it is found else sstring doesnt exist then it return -1



# str="Find Function Return The Index Of Ttring"
# print(str.lower())
# print(str.upper())
# print(str.swapcase())
# print(str.title())
# print(str.capitalize())


# ___________________________________________________________________
# format fun in python>>>>

# print("sunject marks :")
# phy=56
# chem=67
# math=70
# print("physics={} chemistry={}  maths={}".format(phy,chem,math))
# print("physics={0} chemistry={1}  maths={2}".format(phy,chem,math))
# print("physics={x} chemistry={y}  maths={z}".format(x=phy,y=chem,z=math))

# total=phy+chem+math
# print(f"total marks :{total}")
# print("roll no =", "7".zfill(4))

# _____________________________________________________________
# looping>>>>>>

# name ="help4code"
# for i in name:
#     print(i)



# name="prashant"
# i =0
# for x in name:
#     if x == "n":
#         print("char on index ",i,"value :",x)
#         break
#     i=i+1

# print(i)

# a="shiwaleew"
# for i in a:
#     if i =='w':
#         print(i)

# values are compared here>>>>
# x=['A','B','C']
# y=['A','B','C']
# z=[1,2,3,4]
# print(x==y,id(x))
# print(x==z,id(y))
# print(z != z)


# a=50
# b=30
# c=20
# d=10
# print((a+b)*c/d)
# print((a-c)*(c/d))
# print(a+(b*c)/d)
#       >>160.0
# output>>60.0
#       >>110.0

# ____________________________________________________________________
# 1. rstrip()>> remove space from right side
# 2. lstrip()>> remove space from left side
# 3. strip()>> remove space from both side

# city =input("enter city  naem :")
# scity=city.strip()
# if scity=='hydrabad':
#     print("hello hydrabad..adab")
# elif scity=='chennai':
#     print('hello madrasi..vanakkam')
# elif scity == 'banglore':
#     print('hello subhodaya')
# else:
#     print("you entered invalid city")


# __________________________________________________________________________
# replacing the string with another string>>

# s.replace(oldstring, newstring)
# inside s, every occurence of oldstring will be replaced with new string
# s=""
# s1=s.replace("difficult","easy")



# __________________________________________________________________________

# str="gasgg54@#vscsd!s"
# count = 0
# for i in str:
#     if i==str.isdigit or i == (i>=65 and i<91) or i==(i>=97 and i<=122):
#         print(count)
#     else:
#         count +=1
#         print(count)

