with open("Sample.txt", "r") as f:
    f.seek(2, 0)
    print(f.read(4))
