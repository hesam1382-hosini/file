with open("Sample.txt", "r") as f:
    print(f.tell())
    print(f.read(4))
    print(f.tell())
    print(f.read(2))
    print(f.tell())
