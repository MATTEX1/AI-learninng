with open(r'D:\python\my project\AI learning\File management\example .txt', 'w') as file:
    file.write('how to write in file?\n')
with open('example .txt') as example_txt:
    lines = example_txt.readlines()
    for line in lines:
        print(line.strip())


# -------------------------------------------------------
def read_files():
    with open(r'D:\python\my project\AI learning\File management\good.txt', 'r', encoding='utf8') as good:
        good_lines = good.readlines()
        good_words = []
        for line in good_lines:
            good_words.append(line.strip())
    with open(r'D:\python\my project\AI learning\File management\bad.txt', 'r', encoding='utf8') as bad:
        bad_lines = bad.readlines()
        bad_words = []
        for line in bad_lines:
            bad_words.append(line.strip())
    return good_words, bad_words


comment = input('Enter comment . ')
good_words, bad_words = read_files()


def classification(comment, good_words, bad_words):
    good_counter = 0
    bad_counter = 0

    for word in good_words:
        if word in comment:
            good_counter += 1

    for word in bad_words:
        if word in comment:
            bad_counter += 1
    if good_counter > bad_counter:
        return 'Good file.'
    elif good_counter < bad_counter:
        return 'Bad file.'
    elif good_counter == bad_counter:
        return 'Normal file.'
    else:
        return None


print(classification(comment, good_words, bad_words))
