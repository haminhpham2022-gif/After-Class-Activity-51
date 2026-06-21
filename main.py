import os
 
notes1 = [
    "Lorem ipsum dolor sit amet\nLorem ipsum dolor sit amet, consetetur"
]
 
notes2 = [
    "sed eiusmod tempor incidunt ut labore\naboris nisi ut aliquid ex ea commodi\nsunt in culpa qui officia deserunt"
]
 
with open("notes1.txt", "w") as f:
    f.writelines(notes1)
 
with open("notes2.txt", "w") as f:
    f.writelines(notes2)
 

with open("notes1.txt", "r") as f:
    for line in f:
        print(line.strip())
 
 
with open("notes2.txt", "r") as f:
    for line in f:
        words = line.split()
        print(len(words), "words: ", line.strip())
 
file = "allNotes.txt"

if os.path.exists(file):
    print(file, "file already exists")
else:
    print(file, "file not found")

 
if os.path.exists(file):
    os.remove(file)
    print("file removed")
else:
    print("no file to remove. please check again")
 
 
with open(file, "w") as output:
 
    with open("notes1.txt", "r") as file1:
        output.write(file1.read())
  
    with open("notes2.txt", "r") as file2:
        output.write(file2.read())
 
 
with open(file, "r") as f:
    for line in f:
        print(line.strip())