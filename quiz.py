#The code that prints the sum of the values from 1 to 3 using the print() function is print(1+2+3). With reference to this
#code, print the sum of the values from 1 to 5 as follows.

print("The sum of 1 to 5 is:", 1+2+3+4+5)

#The figure below is a flowchart of a program that finds the sum of odd numbers among integers between 1 and 100 and
#prints the sum. Fill in the blanks in the second figure of the following flowchart.

# Initialize variables
N = 1   # starting odd number
S = 0   # sum accumulator

while N <= 100:
    S = S + N
    N = N + 2

print("The sum of odd numbers from 1 to 100 is:", S)

#question 3

n = int(input())
if n % 2 == 0:
    print("n is even")
else:
    print("n is odd")
    
#question 4

print('*' * 30)
print(('#' + ' ') * 15)

#question 5

name = "David Doe"
address = "1600 Wilshire Blvd #205, Los Angeles CA 90017"

print(name)
print(address)

#question 6    

x = 1
y = 0

print(x and y)
print(x or y)
print(not x)
print(not y)

#question 7

a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))

if a == b:
    print("Numbers must not be the same.")
elif a < b:
    print(a, b)
else:
    print(b, a)
    
#question 8

adult = int(input("Are you an adult? (1 if you are an adult, 0 if you are minor): "))
married = int(input("Are you married? (1 if you are married, 0 if you are single): "))

if adult == 1 and married == 1:
    print("You are an adult who is married.")
elif adult == 1 and married == 0:
    print("You are an adult who is single.")
elif adult == 0 and married == 1:
    print("You are a minor who is married.")
else:
    print("You are a minor who is single.")
    

#question 9

for num in range(2, 13):
    is_prime = True
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print(num, ": Prime number")
    else:
        print(num, ": Composite number")
        

#question 10

for num in range(100, 1000):
    digits = [int(d) for d in str(num)]
    if sum(d**3 for d in digits) == num:
        print(num, end=" ")
        
        
#question 11

l1 = ['I like', 'I love']
l2 = ['pancake.', 'kiwi juice.', 'espresso.']

for x in l1:
    for y in l2:
        print(x, y)
        
        
#question 12

person = {'Name': 'David Doe', 'Age': 26, 'Weight': 82, 'Job': 'Data scientist'}

person['Father'] = 'John Doe'

print(person)

#question 13

lst = [5, 6, 3, 9, 2, 12, 3, 8, 7]

max_index = 0
for i in range(1, len(lst)):
    if lst[i] > lst[max_index]:
        max_index = i

# Swap largest element with the last element
lst[max_index], lst[-1] = lst[-1], lst[max_index]

print(lst)

#question 14

maria = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}

average = sum(maria.values()) / len(maria)

print("Average score:", average)

#question 15

import copy

school = {
    'kim': {'age': 16, 'hei': 170, 'grade': 3},
    'lee': {'age': 15, 'hei': 168, 'grade': 2},
    'choi': {'age': 14, 'hei': 173, 'grade': 1}
}

school2 = copy.deepcopy(school)

print("school is school2:", school is school2)

#question 16

scores = (
    ('Hyun', 88, 95, 90),
    ('Kang', 85, 90, 95),
    ('Park', 70, 90, 80),
    ('Hong', 90, 90, 95)
)

# Unpack with zip: names, english, math, science
names, english, math, science = zip(*scores)

average_math = sum(math) / len(math)

print("Average math score:", average_math)                                