"""
a programs the shows a list of systems i have created and then opens it if i select it
"""


print("""____1-create new system____
____2-list all systems____
____3-open system____
____4-quit____""")

import os
import subprocess
os.chdir(r"C:\Users\Daniel\Desktop\Projects\systems")#r is used because python interprets \u as an escape sequence

def create():
    name=input("enter the name of the system ")
    if f"{name}.py" in os.listdir():
        print("system already exists")
        ip=input("do you want to erase the existing system and rewrite it? ")
        if ip.lower()!="yes":
            return
    with open(f"{name}.py","w") as f: # this is safer as it closes the file at the end of the code block no matter what
    #f=open(f"{name}.py","w")                   #formated string; "w"-write mode 
        while True:
            code_line=input("enter code for the system(if done enter'END'): ")
            if code_line=="END":
                break
            f.write(code_line+"\n") #writes code line to the file
        #f.close()
        print("system created")
        subprocess.run(["python",f"{name}.py"])


def list_systems():
    files=os.listdir()
    systems=[file for file in files if file.endswith(".py") and file!=os.path.basename(__file__)]
    systems_dict={}
    x=1
    print("systems:")
    for system in systems:
        print(f"{x}: {system}")
        systems_dict[x]=system
        x+=1
    return systems_dict

def open_system():
    systems_dict=list_systems()
    name=input("enter the corresponding number of the of the system to open ")
    if int(name) not in systems_dict:
        print("invalid number")
        return
    if systems_dict[int(name)] in os.listdir():
        subprocess.run(["python",f"{systems_dict[int(name)]}"])
    else:
        print("system does not exist")


#print(os.getcwd()) - to print current working directry
while True:
    command=input("enter the command number ").strip()
    if command=="1":
        create()

    elif command=="2":
        list_systems()

    elif command=="3":
        open_system()

    elif command=="4":
        break
    else:
        print("invalid command")
    

#my project
#my other project
#github
#javascript
#physics
#math