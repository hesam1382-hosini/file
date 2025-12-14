with open("Sample.txt", "a+") as f:
    f.write("12345")
    f.write("Hello")
    f.seek(3, 0)
    print(f.read())
