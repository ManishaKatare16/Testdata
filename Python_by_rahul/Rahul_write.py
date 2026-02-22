#write a file int another file

with open("Manisha.txt", "r") as reader:
    content = reader.readlines()
    reversed(content)
    with open("Manisha.txt", "w") as writer:
        for line in reversed(content):
            writer.write(line)
