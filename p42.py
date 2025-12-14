lst = ["1", "2", "3\n", "4"]

with open("Sample.txt", "w") as f:
    f.writelines(lst)
