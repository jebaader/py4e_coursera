'''
8.4 Open the file romeo.txt and read it line by line. For each line, split the line into a list of words using the split() method. 
The program should build a list of words. For each word on each line check to see if the word is already in the list and if not 
append it to the list. When the program completes, sort and print the resulting words in python sort() order as shown in the desired 
output.

You can download the sample data at http://www.py4e.com/code3/romeo.txt The file name is in the Input area.
'''

fileName = input('Enter file name:')

h = open(fileName, 'r')

# h = open('romeo.txt', 'r')

lst = list() 

for line in h:
    line = line.split() # strings are not mutable, so we need a variable to take it. Here, I am just using the same variable line
    for word in line:
        if not word in lst:
            lst.append(word)

lst.sort()
print(lst)