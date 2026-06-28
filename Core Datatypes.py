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
'''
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
''''

#Rotate The List
'''
l=[]
n=int(input("Enter the length of the string:"))
for i in range(n):
    elements=input("Enter the Elements:")
    l.append(elements)
l=l[-1:]+l[:-1]
print(l)
'''

#common elements
'''
l=[]
n=int(input("Enter the len:"))
for i in range(n):
    elements=int(input("Enter the list:"))
    l.append(elements)
print(l)
m=[]
n=int(input("Enter the len:"))
for j in range(n):
    elements=int(input("Enter the list:"))
    m.append(elements)
print(m)
common=[]
for k in l:
    for a in m:
        if k==m and k not in common:
            common.append(k)
print("common element:",k)
'''

# Merge Two Lists
'''
l=[]
n=int(input("Enter the len:"))
for i in range(n):
    elements=int(input("Enter the list:"))
    l.append(elements)
m=[]
n=int(input("Enter the len:"))
for j in range(n):
    elements=int(input("Enter the list:"))
    m.append(elements)
l.extend(m)
print(l)
'''

#count of even and odd
'''
l=[]
n=int(input("Enter the len:"))
for i in range(n):
    elements=int(input("Enter the list:"))
    l.append(elements)
even=0
odd=0
for num in l:
    if num % 2 == 0:
        even += 1
    else:
        odd += 1
print("Even count:",even)
print("odd count:",odd)
'''

#sum and average
'''
l=[]
n=int(input("Enter the len:"))
for i in range(n):
    elements=int(input("Enter the list:"))
    l.append(elements)
total=0
for i in l:
    total=total+i
average=total/n
print("sum:",total)
print("Avg:",average)
'''

#sort a element
'''
l=[]
n=int(input("Enter the len:"))
for i in range(n):
    elements=int(input("Enter the list:"))
    l.append(elements)
for i in range(n):
    for j in range(i+1,n):
        if l[i]>l[j]:
            temp=l[i]
            l[i]=l[j]
            l[j]=temp
print("Sort Element:",l)
'''

#list to tuple
'''
l=[]
n=int(input("Enter the len:"))
for i in range(n):
    elements=int(input("Enter the list:"))
    l.append(elements)
print(l)
t=tuple(l)
print(t)
'''

#count occurence of tuple
'''
l=[]
n=int(input("Enter the len:"))
for i in range(n):
    elements=int(input("Enter the list:"))
    l.append(elements)
t=tuple(l)
print("tuple:",t)
x=int(input("Enter the tuple:"))
count = t.count(x)
print("Occurrence of", x, "is", count)

'''

#Maximum and Minimum in Tuple
'''
t = (10, 25, 5, 40, 15)
maximum = t[0]
minimum = t[0]
for i in t:
    if i > maximum:
        maximum = i
    if i < minimum:
        minimum = i
print("Maximum:", maximum)
print("Minimum:", minimum)
'''

#tuple comparision
'''
t1 = (10, 20, 30)
t2 = (10, 20, 40)
if t1 == t2:
    print("Both tuples are equal")
else:
    print("Both tuples are not equal")
'''

#concatenation of tuple
'''
t1 = (10, 20, 30)
t2 = (40, 50, 60)
l = []
for i in t1:
    l.append(i)
for i in t2:
    l.append(i)
t3 = tuple(l)
print("Concatenated Tuple:", t3)
'''
