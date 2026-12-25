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

h = open('mbox-short.txt', 'r')

counts = dict()
emails = list()
for line in h:
    if line.startswith('From '):
        line = line.split()
        emails.append(line[1])

# print(emails)

for email in emails:
    counts[email] = counts.get(email, 0) + 1

# print(counts.items())
big_count = None
big_email = None

for email,count in counts.items():
    if big_count is None or count > big_count:
        big_count = count
        big_email = email

print(big_email, big_count)