from pathlib import Path

def list_files(folder_path):
    folder = Path(folder_path)

    for file in folder.iterdir():
        if file.is_file():
            print(file.name)


list_files("test_files")