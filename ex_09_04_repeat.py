'''
Write a program to read through the mbox-short.txt and 
figure out who has sent the greatest number of mail messages. 
The program looks for 'From ' lines and takes the second word of
 those lines as the person who sent the mail. The program creates 
 a Python dictionary that maps the sender's mail address to a 
 count of the number of times they appear in the file. 
 After the dictionary is produced, the program reads through the dictionary 
 using a maximum loop to find the most prolific committer. 
 The file name is in the Input area.
'''

h=open('mbox-short.txt', 'r')

counts = dict()
email_list = list()

for line in h:
    if line.startswith('From '):
        line = line.split()
        email_list.append(line[1])

for email in email_list:
    counts[email] = counts.get(email, 0) + 1 # left of = is the key definition; right is the value
print(counts)
# I forgot I need to build the dictionary first

# print(email_list)
larger_count = None
larger_count_email = None

for email,count in counts.items():
# I forgot that this logic requires counts.items(), not only counts
    if larger_count_email is None or count > larger_count:
        larger_count = count
        larger_count_email = email

print(larger_count_email, larger_count)
#print(counts)

