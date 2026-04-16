from pathlib import Path 
import shutil

my_files = Path("smallFiles")
backup_file = Path("BackUp")
(my_files / "mozart" / "things").mkdir(parents = True, exist_ok = True)
(backup_file / "mortez").mkdir(parents = True, exist_ok = True)

files_to_add = ["log.txt", "ghost_file.txt", "margin.txt"]
for item in files_to_add:
    file_path = my_files / "mozart" / "things" / item
    print(f'file added -> {item}')

with open("ghost_file.txt", "w") as f:
    f.write("yk freakin luvs coding ")

print("done")

with open("ghost_file.txt", "r") as f:
    my_content = f.read()

print(my_content)
shutil.copytree(my_files, "mortez")
print("files copied to backup folder")

with open("ghost_file.txt", "a") as f:
    f.write("\n and is a python master")

print("file updated")





































