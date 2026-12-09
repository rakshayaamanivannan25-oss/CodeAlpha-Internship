# Task 3 - Simple Automation
import os

print("Automation Started!")

folders = ["Images", "Documents", "Videos", "Music", "Others"]

for name in folders:
    if not os.path.exists(name):
        os.makedirs(name)
        print(f"{name} folder created!")

print("Done! All folders created automatically!")
