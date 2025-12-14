import os

with open("Sample.txt", "w") as f:
    f.write("Hello")
print(f.closed)
os.rename("Sample.txt", "ss.txt")
