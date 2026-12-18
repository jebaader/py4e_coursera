''' 
3.2 Same as 3.1, but handling bad input
'''

msg_str = 'Error, please enter numeric input greater than 0'
hrs  = input('Enter the number of hours you worked: ')

try:
    hrs  = float(hrs)
except:
    print(msg_str)
    quit()

if hrs < 0:
    print(msg_str)
else:
    rate = input('Enter the rate in $/h: ')
    try:
        rate = float(rate)
    except:
        print(msg_str)
        quit()
        
    if rate < 0:
        print(msg_str)
        quit()
    else:
        if hrs < 40:
            pay = hrs * rate
        else:
            pay = 40 * rate + (hrs - 40) * 1.5 * rate

        print('Pay:',pay)
    




