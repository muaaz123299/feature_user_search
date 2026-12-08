import os
import json
os.makedirs("github_tracker",exist_ok=True)
os.chdir("github_tracker")
with open("main.py","w")as file:
    file.write("print('n')")
with open("api.py","w")as file:
    file.write("print('n')")
with open("database.py","w")as file:
    file.write("print('n')")
os.makedirs("DATA",exist_ok=True)
os.makedirs("README.md",exist_ok=True)
os.chdir("DATA")
with open("user.json","w")as file:
    