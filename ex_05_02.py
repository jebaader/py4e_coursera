'''
5.2 Write a program that repeatedly prompts a user for integer numbers until the user enters 'done'. Once 'done' is entered, print out the 
largest and smallest of the numbers. If the user enters anything other than a valid number catch it with a try/except and put out an 
appropriate message and ignore the number. Enter 7, 2, bob, 10, and 4 and match the output below. 
'''


def print_error_msg():
    print('Invalid input')

num_smallest = None
num_largest  = None

while True :
    sval = input('Enter a number: ')

    if sval == 'done':
        break

    try:
        fval = int(sval) 
    except:
        print_error_msg()
        continue

    if num_smallest is None:
        num_smallest = fval
    elif fval < num_smallest:
        num_smallest = fval

    if num_largest is None:
        num_largest = fval
    elif fval > num_largest:
        num_largest = fval

print('Maximum is', num_largest)
print('Minimum is', num_smallest)


