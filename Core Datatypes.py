#Finding Highest Values
'''
l=[]
n=int(input("Enter the length of the string:"))
for i in range(n):
    elements=input("Enter the Elements:")
    l.append(elements)
print(l)
highest=l[0]
for j in l:
    if j>highest:
        highest=j
print ("high  value:",highest)
'''

#Second Hightest value
'''
l = []
n = int(input("Enter the length: "))

for i in range(n):
    elements = int(input("Enter the element: "))
    l.append(elements)
print(l)
largest =l[0]
second_largest=l[0]

for j in l:
    if j > largest:
        second_largest = largest
        largest = j
    elif j> second_largest and j!= largest:
        second_largest = num

print("Second largest number:", second_largest)
'''


#Finding Duplicate value
'''
l=[]
n=int(input("Enter the length:"))
for i in range(n):
    elements=int(input("Enter the values:"))
    l.append(elements)
print(l)
for i in range(len(l)):
    for j in range(i+1,len(l)):
        if l[i]==l[j]:
            print("Duplicate value:",l[i])
'''

#List functions
'''
l=[1,2,3,4,5]
print(l)
l.clear()#clear
print(l)
l=[1,2,3,4,5]
l.copy()
print(l.copy())
l.append(6)
print(l)
l=[1,3,4,5,2,4,4]
print(l.count(4))
l.extend([2,3,4,5])
print(l)
print(l.index(3))
l.insert(3,66)
print(l)
l=[1,3,4,5,2,4,4]
l.pop()
print(l)
l.remove(5)
print(l)
l.sort()
print(l)
l.reverse()
print(l)
l=[1,22.0,True,"Done"]
print(l)
'''

#user input
'''
l=[]
n=int(input("Enter the Length:"))
for i in range(n):
    elements=int(input("Enter the Value:"))
    l.append(elements)
print(l)
'''

#largest and Smallest value
'''
l=[]
n=int(input("Enter the length of the string:"))
for i in range(n):
    elements=input("Enter the Elements:")
    l.append(elements)
print(l)
highest=l[0]
lowest=l[0]
for j in l:
    if j>highest:
        highest=j
print ("high  value:",highest)
for k in l:
    if k<lowest:
        lowest=k
print("lowest value:",lowest)
'''

#Remove Duplicate Elements
'''
l=[]
n=int(input("Enter the length of the string:"))
for i in range(n):
    elements=input("Enter the Elements:")
    l.append(elements)
print(l)
for i in range(len(l)):
    for j in range(i+1,len(l)):
        if l[i]==l[j]:
            print("Duplicate:",l[i])
'''

#Reverse the list
'''
l=[]
n=int(input("Enter the length of the string:"))
for i in range(n):
    elements=input("Enter the Elements:")
    l.append(elements)
print(l)
l.reverse()
print(l)
'''

#palindrome
n=int(input("Enter the value:"))
reverse=0
temp=0
while temp>0:
    d=temp%10
    reverse=reverse*10+d
    temp=temp//10
print(reverse)
if reverse==n:
    print("palindrom")
else:
    print("not palindrome")
