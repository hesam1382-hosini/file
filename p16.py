import pathlib

pth = pathlib.Path.home() / "1" / "Python" / "test.py"

print(pth.resolve())
