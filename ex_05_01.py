'''
Exercise 5.1: Write a program which repeatedly reads numbers until the user enters "done". Once "done" is entered, 
print out the total, count, and average of the numbers. If the user enters anything other than a number, 
detect their mistake using try and except and print an error message and skip to the next numb

Enter a number: 4
Enter a number: 5
Enter a number: bad data
Invalid input
Enter a number: 7
Enter a number: done
16 3 5.333333333333333

'''

def print_error_msg():
    print('Invalid input')

c=0 # count
t=0 # total
n=0


while n != 'done':
    n = input('Enter a number: ')

    if n=='done':
        break

    try:
        n = float(n)
        c = c + 1
        t = t + n
    except:
        print_error_msg()
        continue

if c==0:
    print(t, c, '0/0')
else:
    print(t, c, t/c)



    