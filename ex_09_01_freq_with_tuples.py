
h = open('clown.txt')
words_dict = dict()
words_list = list()

for line in h :
    line = line.split()
    for word in line :
        if word not in words_dict:
            words_dict[word] =  1
        else :
            words_dict[word] = words_dict.get(word, 0) + 1

# print(words_dict.keys())
# print(words_dict)

for k,v in words_dict.items() :
    words_list.append((v,k))

words_list = sorted(words_list, reverse=True)

print(type(words_list))

for i in range(5) :
    print(words_list[i][1], words_list[i][0])



