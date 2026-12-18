h = open('text.txt')
'''
c=0
for cheese in h:
    c=c+1
    print(cheese)

print(c)

################

inp = h.read()

print(len(inp))

print(inp)

################
'''

for line in h:
    line = line.rstrip()
    if line.startswith('I love'):
        print(line)