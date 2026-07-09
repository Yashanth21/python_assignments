from util import seclargest
num=[]
print("ENter the marks into the list")
num = list(map(int, input().split()))
value=seclargest(num)
print(f"Sec largest number is :{value}")