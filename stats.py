def get_num_words(text):
    words = text.split()
    return len(words)

def get_num_char(text):
    low_text = text.lower()
    dictionnary = {}    
    for c in low_text :
        if c in dictionnary:
            dictionnary[c] += 1
        else:
            dictionnary[c] = 1
    return dictionnary


def sort_on(dic):
    sorted_dic = {k: v for k, v in sorted(dic.items(), key=lambda item: item[1], reverse=True) if k.isalpha()}
    for char, count in sorted_dic.items():
        print(f"{char}: {count}")
    return sorted_dic




    
