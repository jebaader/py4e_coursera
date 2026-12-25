
h = open('clown.txt')
words_dict = dict()

for line in h :
    line = line.split()
    for word in line :
        if word not in words_dict:
            words_dict[word] =  1
        else :
            words_dict[word] = words_dict.get(word, 0) + 1

# print(words_dict.keys())
# print(words_dict)

maxWord = None
maxCount = None

for word,count in words_dict.items() :
    if maxCount is None or count > maxCount :
        maxWord = word
        maxCount = count

print(maxWord, maxCount)

while False :
    word = input('Search a word: ')
    if word == 'done' :
        quit()
    elif word in words_dict.keys() :
        print('Word has been found')
    else :
        print('Word has not been found')
