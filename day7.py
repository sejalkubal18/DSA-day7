# d = {"c":3,"b":3,"a":1}

# # Ascending order (by key)
# asc = dict(sorted(d.items()))
# print("Ascending :", asc)

# # Descending order (by key)
# desc = dict(sorted(d.items(), reverse=True))
# print("Descending :", desc)




# d = {"c":3,"b":3,"a":1}

# if len(d) == 0:
#     print("Empty dictionary :", 0)
# else:
#     print("Dictionary is not empty")




# d = {"a":1,"b":2,"c":3,"d":None,"e":"Five"}

# count = 0

# for v in d.values():
#     if isinstance(v,int):
#         count += 1

# print("Number of numeric values:", count)






# import sys
# class Queue:
#     def __init__(self,queueSize):
#         self.queuelist=[]
#         self.queueSize =queueSize

#     def isFull(self):
#         if len(self.queuelist)==self.queueSize:
#             return True
#         else:
#             return False

#     def Enqueue(self,value):
#         if self.isFull():
#             print("Queue is full")
#         else:
#             self.queuelist.append(value)
        

#     def displayQueue(self):
#         print("-----------------")
#         print(self.queuelist)
#         print("-----------------")
#     def isEmpty(self):
#         if self.queuelist ==[]:
#             return True
#         else:
#             return False
        
#     def dequeue(self):
#         if self.isEmpty():
#             return "Queue is empty"
#         else:
#             return self.queuelist.pop()
        
#     def deleteQueue(self):
#         self.queuelist= None
#         return " delet Queue"
    
#     def peek(self):
#         if self.isEmpty():
#             return "Queue is Empty"
#         else:
#            return self.queuelist[0]


# size= int(input("enter  a size of Queue"))

# queueObj = Queue(size)
# while True:
  
#     print("1.Enqueue")
#     print("2.display")
#     print("3.is empty")
#     print("4.Dequeue")
#     print("5.delete")
#     print("6.peek")
#     print("7.exit")



#     choice=int(input("eneter your choice"))
#     if choice ==1:
#         val = int(input("enetr value for stack"))
#         queueObj.Enqueue(val)
#     elif choice ==2:
#         queueObj.displayQueue()
#     elif choice==3:
#         print(queueObj.isEmpty())
#     elif choice==4:
#         print(queueObj.dequeue())
#     elif choice ==5:
#         print(queueObj.deleteQueue())
#     elif choice ==6:
#         print(queueObj.peek())
#     elif choice==7:
#         sys.exit()


# def findbiggestNumber(array):
#     fistValue=array[0]
#     for i in range(1,len(array)):
#         if array[i]>fistValue:
#             fistValue=array[i]
#     return fistValue        


# array=[ 2,4,5,6,7,1,9,3,4,5,6]
# print(findbiggestNumber(array))



# def count_special_and_spaces(message):
#     special_count = 0
#     space_count = 0

#     for ch in message:
#         if ch == " ":
#             space_count += 1
#         elif not ch.isalnum():  # checks special characters
#             special_count += 1

#     return special_count, space_count


# # Input
# msg = input("Enter the message: ")

# # Function call
# special, spaces = count_special_and_spaces(msg)

# # Output
# print("Special Characters:", special)
# print("Spaces:", spaces)





# import math

# # Input
# n = int(input("Enter number of plots: "))
# areas = list(map(int, input("Enter plot areas: ").split()))

# count = 0

# # Check each area
# for area in areas:
#     root = int(math.sqrt(area))
#     if root * root == area:
#         count += 1

# # Output
# print("Number of square plots:", count)


# def linearSearch(array,target):
#     for i in range(len(array)):
#         if array[i]==target:
#             return i
#     return -1

# array=[1,2,3,4,5,6,7,8,9]
# target=5
# result=linearSearch(array,target)
# if result==-1:
#     print("Not found")
# else:
#     print("Elements found at index no=",result)



# Binary Search
#Binary  search is faster that linear search
#Works only for sorted array
# def binarySearch(array,target):
#     # mid=len(array)//2
#     start=0
#     end=len(array)-1
#     while start<=end:
#         mid=(start+end)//2
#         if array[mid]==target:
#             return mid
#         elif array[mid]<target:
#             start=mid+1
#         else:
#             end=mid-1    
#     return -1

# sorted_array=[1,2,3,4,5,6,7,8,9,10]
# target=88
# result=binarySearch(sorted_array,target)
# if result==-1:
#     print("Element not found")
# else:
#     print("Element fount at index=",result) 




# #LinkedList

# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None

# class LinkedList:
#     def __init__(self):
#         self.head=None

# linkedlist=LinkedList()
# linkedlist.head=Node(5)  #first node
# second         =Node(10)
# third          =Node(45)
# fourth         =Node(20)

# #Linking part
# linkedlist.head.next=second
# second.next=third
# third.next=fourth

# print(linkedlist.head.data)
# print(second.data)
# print(third.data)
# print(fourth.data)
# #display linkedlist
# while linkedlist.head!=None:
#     print("|",linkedlist.head.data,"|",linkedlist.head.next,"->",end=" ")
#     linkedlist.head=linkedlist.head.next



#matrix representation
# rows = int(input("Enter rows: "))
# cols = int(input("Enter columns: "))

# matrix = []

# for i in range(rows):
#     row = []
#     for j in range(cols):
#         value = int(input(f"Enter value for position [{i}][{j}]: "))
#         row.append(value)
#     matrix.append(row)

# print("\nMatrix is:")
# for r in matrix:
#     print(r)



# LinkedList Menu Driven Program

# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None


# class LinkedList:
#     def __init__(self):
#         self.head = None

#     # 1. Add first node
#     def add_first_node(self, data):
#         if self.head is None:
#             self.head = Node(data)
#         else:
#             print("First node already exists")

#     # 2. Insert at beginning
#     def insert_begin(self, data):
#         new_node = Node(data)
#         new_node.next = self.head
#         self.head = new_node

#     # 3. Insert in between (after given value)
#     def insert_between(self, prev_value, data):
#         temp = self.head
        
#         while temp is not None:
#             if temp.data == prev_value:
#                 new_node = Node(data)
#                 new_node.next = temp.next
#                 temp.next = new_node
#                 return
#             temp = temp.next

#         print("Value not found")

#     # 4. Insert at end
#     def insert_end(self, data):
#         new_node = Node(data)

#         if self.head is None:
#             self.head = new_node
#             return

#         temp = self.head
#         while temp.next is not None:
#             temp = temp.next

#         temp.next = new_node

#     # 5. Display list
#     def display(self):
#         temp = self.head
        
#         if temp is None:
#             print("List is empty")
#             return

#         while temp is not None:
#             print("|", temp.data, "| -> ", end="")
#             temp = temp.next
#         print("None")


# # -------- MENU --------

# ll = LinkedList()

# while True:
#     print("\n1. Add First Node")
#     print("2. Insert Node at Beginning")
#     print("3. Insert Node in Between")
#     print("4. Insert Node at End")
#     print("5. Display")
#     print("6. Exit")

#     choice = int(input("Enter choice: "))

#     if choice == 1:
#         value = int(input("Enter value: "))
#         ll.add_first_node(value)

#     elif choice == 2:
#         value = int(input("Enter value: "))
#         ll.insert_begin(value)

#     elif choice == 3:
#         prev = int(input("Insert after value: "))
#         value = int(input("Enter new value: "))
#         ll.insert_between(prev, value)

#     elif choice == 4:
#         value = int(input("Enter value: "))
#         ll.insert_end(value)

#     elif choice == 5:
#         ll.display()

#     elif choice == 6:
#         print("Exit")
#         break

#     else:
#         print("Invalid choice")







import sys
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class Linkedlist:
    def __init__(self):
        self.head = None
        self.tail = None


    def AddNode(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self. tail = node


    def display(self):
        
        current = self.head  #temp pointing
        if current is None:
            print("Linked list is empty")
            return
        while current:
            
            print("|", current.data, "|", end=" -> ")
            current = current.next
        
        print("None")
                
    def AddAtbeginning(self, value) :
        node = Node(value)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            node.next = self.head
            self.head = node   


    def AddInBetween(self, value):
        node = Node(value)
        index=int(input("enter index number"))
        if self.head is None:
            self.head = node
            self.tail = node
        elif index == 0:
            node.next=self.head
            self.head=node
        else:
            temp=self.head 
        for _ in range(index -1):
            temp=temp.next
        node.next=temp.next
        temp.next=node









    def AddAtEnd(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
            self.tail = node

        else:
            self.tail.next = node
            self.tail = node    



if __name__ == "__main__":
    object = Linkedlist()

    while True:
        print("1.Add node in linked list: ")
        print("2.Add node at beginning: ")
        print("3.Add node in between: ")
        print("4.Add node at end: ")
        print("5.Display linked list: ")
        print("6.Exit: ")

        choice = int(input("enter your choice: "))

        if choice == 1:
            value = int(input("enter value here: "))
            object.AddNode(value)
        

        elif choice == 2:
            value = int(input("enter value here: "))
            object.AddAtbeginning(value)

        elif choice == 3:
            value = int(input("enter value here: "))
            object.AddInBetween(value)

        elif choice == 4:
            value = int(input("enter value here"))
            object.AddAtEnd(value)   

        elif choice == 5:
            object.display()

        else:
            sys.exit()