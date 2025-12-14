import pickle

myInt = 42
myString = "Hesam"
myList = ["Python", "C#", "Qt"]
myDict = {"name": "Hesam", "family": "Hosseini"}

with open("MyData.bin", "wb") as f:
    pickle.dump(myInt, f)
    pickle.dump(myString, f)
    pickle.dump(myList, f)
    pickle.dump(myDict, f)

print("DONE")
