import pathlib
import os

os.mkdir("Log")

pth = pathlib.Path("Log")

print(pth.is_dir())
