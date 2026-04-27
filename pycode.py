num1=int(input("Enter no. of elements in list1 : "))
list1=[]
for i in range(num1):
    num=int(input("Enter element : "))
    list1.append(num)
num2=int(input("Enter no. of elements in list2 : "))
list2=[]
for i in range(num2):
    num=int(input("Enter element : "))
    list2.append(num)
list3=list1+list2
list3.sort()
print("Final sorted list : ",list3)