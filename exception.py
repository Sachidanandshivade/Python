import threading 

n1 = int(input())
n2 = int(input())

def div(n1,n2):
    if n2 < 1:
        raise ValueError("enter a number equal to 1 or greater than 1")
    res = n1/n2
    print(f"{res}")

try:
    div(n1,n2)
except ValueError as e:
    print(f"{e}")

thread1 = threading.Thread(target=div,args=(n1,n2))
thread1.start()
thread1.join()


with open("object.py","r") as file:
    result = file.read()
    print(result)

with open("object.py","a") as file:
    result = file.write("this is the extra line added\n")
    print(result)