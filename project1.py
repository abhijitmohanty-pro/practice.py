from pathlib import Path
def readfileandfolder():
     path=Path('')
     item=list(path.rglob('*'))
     for i,item in enumerate(item):
        print(f"{i+1}:{item}")
def creating():
    name=input("type a name: ").strip()
    path=Path(name)
    data=input("write what you want :- ")
    with open(path,'w') as e:
        e.write(data)

print(" abhijit mohanty")
print("what are you doing now")
print("the sky looks blue")
n=int(input("ty-pe someyhing :"))  
if n==2:
   print("file started")
   creating()