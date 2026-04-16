import zipfile

with open("fighter.txt", "w") as f:
    f.write("throw punches ")

print('done ')
with open("guns.txt", "w") as f:
    f.write("guns ready ")

with zipfile.ZipFile("my_game.zip", "w") as my_zip:
    my_zip.write("fighter.txt")
    my_zip.write("guns.txt")

print('files zipped ')

with zipfile.ZipFile("my_game.zip", "r") as my_zip:
    my_content = my_zip.namelist()
    my_zip.extractall()

print(my_content)