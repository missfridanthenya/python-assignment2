#create an empty list 
my_list =[]
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

#insert 15 at index 1
my_list.insert(1, 15)

#Extend the list
my_list.extend((50, 60, 70))

#Remove the last element
my_list.pop()

#Soort in ascending order
my_list.sort()

#Find and print the index of 30
index_30 = my_list.index(30)
print("List", my_list)
print("Index of 30:", index_30)
