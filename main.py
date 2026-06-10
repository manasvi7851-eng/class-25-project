class fruits:
    def __init__(self,name,color):
        self.name = name
        self.color = color
    def display(self):
        print(f"The fruit is {self.name} and the color is {self.color} ")
object1 = fruits("Mango","Yellow")
object1.display()
object2 = fruits("Apple","Red")
object2.display()