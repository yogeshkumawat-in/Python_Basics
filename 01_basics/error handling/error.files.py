f = open("youtube.txt","w")

try:
    f.write("chai aur code ")
finally:
    f.close()
with open("youtube.txt","w") as file:
    file.write("Yogesh is a sensior guy") 
f = open("youtube.txt","r")
Read = f.read()
print(Read)