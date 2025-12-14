with open("Sample.txt", "rb") as f:
    print(f.read(4))
    f.seek(2, 1)
    print(f.read())
