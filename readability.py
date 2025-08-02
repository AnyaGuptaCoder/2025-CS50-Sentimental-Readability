def count_letters(phrase):
    num = 0
    for i in p:
        if (ord(i) >= 65 and ord(i) <= 90):
            num = num+1
        if (ord(i) >= 97 and ord(i) <= 122):
            num = num+1
    return num


def count_words(phrase):
    num = 1
    for i in p:
        if (i == ' '):
            num = num+1
    return num


def count_sentences(phrase):
    num = 0
    for i in p:
        if (i == '.' or i == '?' or i == '!'):
            num = num+1
    return num


p = input("Text: ")
letters = float(count_letters(p))
words = float(count_words(p))
sentences = float(count_sentences(p))
index = (letters / words) * 5.88 - (sentences / words) * 29.6 - 15.8
c = round(index)
if (c < 1):
    print("Before Grade 1")
elif (c > 15):
    print("Grade 16+")
else:
    print("Grade " + str(c))
