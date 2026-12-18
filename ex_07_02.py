'''
7.2 Write a program that prompts for a file name, then opens that file and reads through the file, looking for lines of the form:

X-DSPAM-Confidence:    0.8475

Count these lines and extract the floating point values from each of the lines and compute the average of those values and produce an output as shown below. 

Do not use the sum() function or a variable named sum in your solution.

You can download the sample data at http://www.py4e.com/code3/mbox-short.txt The file name is in the Input area.
'''

count = 0
total = 0

h = input('Enter the file name: ')

h = open(h, 'r')
#h = open('mbox-short.txt')

for line in h:
    line = line.rstrip()
    if not line.startswith('X-DSPAM-Confidence:'):
        continue
    
    commaPos = line.find(':')
    sNum = line[commaPos+1:]
    sNum = sNum.strip()
    fNum = float(sNum)
    #print(commaPos, fNum)
    count = count + 1
    total = total + fNum
    #print(line)

#print(count, total, total/count)
print('Average spam confidence:', total/count)