import os, subprocess
#os.chdir(r"C:\Users\Daniel\Desktop\Projects\systems")
files=os.listdir()
systems=[file for file in files if file.endswith(".py") and file !=os.path.basename(__file__)]
systems_dict={}
x=1
for system in systems:
    systems_dict[x]=system
    x+=1
print("systems:")
print(systems_dict)