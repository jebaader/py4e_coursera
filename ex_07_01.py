'''
7.1 Write a program that prompts for a file name, then opens that file and reads through the file, 
and print the contents of the file in upper case. Use the file words.txt to produce the output below. 
The file name is in the Input area.

You can download the sample data at http://www.py4e.com/code3/words.txt
'''

'''
# My solution
fileName = input('Enter the file name: ')

h = open(fileName, 'r')

text = h.read().rstrip().upper()
print(text)
'''

# Chuck's solution
h = open('words.txt', 'r')

for line in h:
    line = line.rstrip()
    print(line.upper())