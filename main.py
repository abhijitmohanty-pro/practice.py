import os
class File:
    def __init__(self,name,data):
        self.name=name
        self.data=data
    def createfile(self):
       p= open(self.name,'w')
       data=input(" give data : ")
       p.write(data) 
    def readfolder(self):
        if self.name.exists():
            p=open(self.name,'r')
            p.read()
        else:
            print(f"such file not exist")
    def updatefolder(self):
        print(f"1 for name change")
        print(f"2 for overwrite ")
        print(f"3  for delete") 
        r=input(" give : ")
        if(r==1):
            if self.name.exists():
                name=input(" give a name: ")
                self.name.rename(name)
            else:
                print(f" it does not exist")
        # elif(r==2):
        #     p=open(self.name,'w')
        #     data=input(" write what u want")
        #     p.write()              
        # else:
        #     os.remove(self.name)

s1=File("sona.txt"," My name is sivani Mohanty and studying .")
