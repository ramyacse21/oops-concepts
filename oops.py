class dog:
  def __init__(self,name,age):
    self.name =name
    self.age=age
#object:
dog1=dog("rosi",3)
print(dog1.name) 

##practice 

# Creating a class
class Student:
    # Constructor (runs when object is created)
    def __init__(self, name, course):
        self.name = name
        self.course = course

    # Method (function inside class)
    def display_info(self):
        print(f"Name: {self.name}, Course: {self.course}")

# Creating objects
s1 = Student("Ramya", "Data Analytics")
s2 = Student("Visky", "Computer Science")

# Calling methods
s1.display_info()
s2.display_info()

# output
# Name: Ramya, Course: Data Analytics  
#Name: Visky, Course: Computer Science
