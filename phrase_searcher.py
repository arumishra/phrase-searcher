#we will search for a partcular phrase
import os
root=os.getcwd()
files=os.listdir()
phrase=input()
size=len(phrase)
fils=[]
folders=[]
#perform bfs to find all text files
folders.append(root)

while len(folders)!=0:
    os.chdir(folders[0])
    root=os.getwd()
    folders.pop(0)
    if os.path.isdir(root):
        files=os.listdir()
        for file in files:
            path=os.path.join(root,file)
            if os.path.isfile(path):
                fils.append(path)
        for file in files:
            path=os.path.join(root,file)
            if os.path.isdir(path):
                folders.append(path)
                
#chunker
def chunker(line):
    line=line.split(" ")
    new_list=[]
    if len(line)>=size:
        for i in range(len(line)-size+1):
            word=line[i:i+size]
            word=" ".join(word)
            new_list.append(word)

    else:
        new_list.append(" ")
    return new_list 
    
#finding if phrase is present or not  
def present(file):
    f=open(file,'r')
    lines=f.readlines()
    for line in lines:
        line=chunker(line)
        if phrase in line:
            yo=1
            break
    if yo==1:
        return 1
    else:
        return 0
      
#now we have all the files 

isthere=[]
for file in fils:
    ispresent=present(file)
    if ispresent:
        isthere.append(file)


print("the files having the phrase are\n")
for file in isthere:
    print(file)
        




