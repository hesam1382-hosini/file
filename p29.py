import os

file = open("Sample.txt", "w")
file.write("123456")
file.close()

os.rename("Sample.txt", "s.txt")

print(file.closed)
