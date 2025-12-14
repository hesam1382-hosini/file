import pathlib

pth = pathlib.Path("Sample.txt")

print(pth.resolve().anchor)
