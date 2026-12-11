import os

# Path of the directory
path = '/apps'

# List and print directory contents
contents = os.listdir(path)

for item in contents:
    print(item)
