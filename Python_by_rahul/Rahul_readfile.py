file = open('Manisha.txt')
#read all content
print(file.read()) #read complete file
print("hello")

file.close()

file = open("manisha.txt")
print(file.readline())
print(file.readline())

file.close()

file = open("Manisha.txt")
print(file.read(5))
file.close()

file = open("Manisha.txt")
line = file.readline()
while line!="":
    print(line)
    line = file.readline()
file.close()

print("read by one line")
### optimize code for  file read
with open('Manisha.txt') as file:
    print(file.read())