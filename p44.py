import pickle

with open("MyData.bin", "rb") as f:
    myInt = pickle.load(f)
    myString = pickle.load(f)
    myList = pickle.load(f)
    myDict = pickle.load(f)

print(myInt)
print(myString)
print(myList)
print(myDict)
