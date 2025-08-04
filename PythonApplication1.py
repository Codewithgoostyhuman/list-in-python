#creating a list



movies = ["The Legend of Maula Jutt","Shiddat", "Jutt and Juliet 3","Murder Mystery 1","Almost Cops"]

'''#access elements
print(movies[::2]) #printing 1st 3rd and Last index
 #changing 2nd index
movies[1] = "Murder Mystery 2"
print(movies)

#removing 3rd movie
movies.remove("Murder Mystery 2") 
print(movies)

#adding an element at the end of the list
movies.append("Shiddat")
print(movies)

#using del keyword to delete element
del movies[2:3]
print(movies)

#using pop() method to delete element
movies.pop(0)
print(movies)

#using clear() method to delete element
#movies.clear()
#print(movies) 

#print number of elements in the list using len()
print(len(movies))


#using a for loop to print each item
for i in movies:
    print(i)'''


numbers = [0,1,2,3,4,5,6,7,8,9,10]
"""for i in numbers:
    if i%2==0:
        print(i)"""


'''sum = 0
for i in numbers:
    sum+=i;
print(sum)'''


'''if 2 in numbers:
    print("found")'''

'''numbers.reverse()
print(numbers)'''

fruits = ["Mango","banana","Apple","banana","Guava","Berry","banana","banana","banana","banana","banana","banana"]
print(fruits.count("banana"))
    




