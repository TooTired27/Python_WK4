
try:
    file =open("newHere.txt","w")
    data="I quite new to this...\n"
    file.write(data)
    file=open("newHere.txt","r")
    data=file.read()
    file=open("newHere.txt","a")
    file.write("I am learning python.")
    file=open("newHere.txt","r")
    data=file.read()
    print(data)
except FileNotFoundError:
    print("File not found")
finally:
    file.close()