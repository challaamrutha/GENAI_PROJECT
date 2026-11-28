import os

def list_files(folder):
    if os.path.exists(folder):
        for file in os.listdir(folder):
            print(file)
    else:
        print("Folder not found")