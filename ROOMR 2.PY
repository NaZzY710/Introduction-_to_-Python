#BASICS AND VARIABLES
#CREATE A VARIABLE CALLED AGE AND STORE YOUR AGE.PRINT IT
age = 26
#print (age)

#create two variables a and b with values 10 and 5.Print their sum.
a=10
b=5
#print (a + b)
a,b= 10,5
#print(a+b)

#multiply two numbers and print the result
#print(a * b)

#Divide 20 by 4 
#print (20//4)
#// is for no decimal point

#write a program that says 'python is fun'
#print ('PYTHON IS FUN')

#USER INPUT
#ASK THE USER FOR THEIR NAME AND PRINT IT FOLLOWED BY HELLO
#name = input('what is your name: ')
#print('hello, '+ name)

#Ask the two numbers and print their sum
#first_num= int(input('Enter first num: ' ))
#second_num= int(input('Enter second num: '))
#print (first_num + second_num)

#float method
#first_num= float(input('Enter first num: ' ))
#second_num= float(input('Enter second num: '))
#print (first_num + second_num)

#ask the user for their age and print how old they would be next year
#age = (int(input('how old are you: ')))
#print ('Next year, you will be, ' , age + 1)

#OPERATORS AND LOGIC
#WRITE A PROGRAM THAT CHECKS IF A NUMBER IS GREATER THAN 10?
#
#num = int(input('Enter a num: '))
#if num > 10:
    #print ('greater than 10')
#else:
    #print('less or equal to 10')

#WRITE A PROGRAM THAT CHECKS IF NUM IS EVEN OR ODD
#num= int(input('Enter a num: '))
#if num %2==0:
    #print('num is even')
#else: 
    #print('num is odd')

 #compare two nums and print true if they are equal 
#x =   int(input('Enter a num: '))
#y =   int(input('Enter a num: '))
#if x == y:
   # print('true')
#else: 
    #print('false')

#second method
#x =   int(input('Enter a num: '))
#y =   int(input('Enter a num: '))
#print(x ==y)

#third method
#a, b = 5, 5
#print (f'Are {a} and {b} equal? {a==b}')

 #12.write a num that checks if a num is btw 1 and 100
#number= 25
#if 1 <= number <= 100:
    #print("The number is between 1 and 100.")
#else:
    #print("The number is not bcetween 1 and 100.")

#another approach
#number = 50
#if number in range(1, 101):  # range is exclusive of stop value
    #print(f"{number} is between 1 and 100")
#else:
    #print(f"{number} is not between 1 and 100")


#IF AND ELSE
#WRITE A PROGAM THAT PRINTS 'PASS' IF A SCORE IS 50&ABOVE, ELSE PRINT 'FAIL'
#score = float(input("Enter your score: "))
#if score >= 50:
    #print("Pass")
#else:
    #print("Fail")

#ASK THE USER FOR THEIR AGE AND PRINT ADULT OR MINOR
#Age = int(input('How old are you?: '))
#if Age >= 18:
    #print('Adult')
#else:
    #print('Minor')
#another approach
#Approach 2: Using match-case 
#age = int(input("Enter your age: "))
#match age:
    #case x if x < 0:
        #print("Invalid age")
    #case x if x < 18:
        #print("Minor")
    #case _:
        #print("Adult")

#15. ask for a program that checks if a num is positive or negative
#num= (input('Enter a num: '))
#if num >= 0:
    #print=('positive')
#else:
    #print= ('negative')

#16.Write a program that checks if a password equals "python123".
#password = str(python + 123)
#print('password')

#17.Use a for loop to print numbers from 1 to 10. 
num=1 
for i in range (1,11): 
    print (num)                                   
#18.Use a for loop to print your name 5 times.
#19.Use a while loop to print numbers from 1 to 5.
#20.Use a loop to print all even numbers between 1 and 20.
#SECTION F — LISTS (21–24)
#21.Create a list of 5 fruits and print the list.
#22.Print the first and last item in a list.
#23.Add a new item to a list and print the updated list.
#24.Use a loop to print each item in a list.
#SECTION G — TUPLES & SETS (25–26)
#25.Create a tuple of 3 colors and print it.
#26.Create a set with duplicate numbers and print the result.
#SECTION H — DICTIONARIES (27–28)
#27.Create a dictionary with your name, age, and course. Print it.
#28.Print only the name from the dictionary.
#SECTION I — FUNCTIONS (29–30)
#29.Write a function that prints “Welcome to Python”.
#30.Write a function that takes two numbers and returns their sum.