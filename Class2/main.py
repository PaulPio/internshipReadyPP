message = "welcome to CIS"
print(message)
print(type(message))
print(type(2025))
print(type(3.14))
print(type(3==6/2))

first_name = "John"
last_name = "Doe"
print(first_name + " " + last_name)
print(first_name + last_name)
print(first_name,last_name)


a = 2
b= 3
print(a+b) #addition
print(a-b) #subtraction
print(a*b) #multiplication
print(a/b) #division
print(a%b) #modulus (remainder of division)
print(a**b) #exponentiation
print(a//b) #integer division


professor = ["Richard", "Kianoosh", "Debra","Leo","Jason","Sadjadi"]

print(type(professor))

print(professor)

print(professor[0])

print(professor[-2])

print(professor[1:4]) #accesing elements from 1 to 4

print(professor[2:]) #accessing elements from index 2 to the end

print(professor[:3]) #accessing elements from the start to index 3

print(professor[:]) #accessing all elements, copy of the list

professor.append("Agoritza") #adding an element to the list
print(professor)


professor.extend(["Bob", "Greg","Alice"]) #adding multiple elements to the list
print(professor)
professor.remove("Leo") #removing an element from the list
print(professor)   

x=professor.pop() #removing the last element from the list
print(x)

y=professor.index("Debra") #finding the index of an element
print(y)

z = professor.count("Debra") #counting occurrences of an element
print(z)

professor.reverse() #reversing the list
print(professor)

professor.sort() #sorting the list in ascending order
print(professor)

for i in professor:
   # print(i.title()) #printing each element in the list with the first letter capitalized
    if len(i)>4:
        print(i.lower()) #printing the element in lowercase if its length is greater than 4
    else:
        print(i.upper())


print("FIU") #printing FIU after each name


#Dictionaries, key-value pairs in curly braces {} , mutable data types

water_Data = {
    "date" : ["2025/09/02","09/03/2025","09/04/2025"],
    "location" : "Miami",
    "temperature" : [85,92.3,55.6],
    "oxygenConcentration": [8.1,7.5,9.0],
}

print (water_Data)


import pandas as pd

df = pd.DataFrame(water_Data) #creating a dataframe from the dictionary
print(df) #creating a dataframe from the dictionary
#Sets, unordered collection of unique elements in curly braces {}, mutable data types

