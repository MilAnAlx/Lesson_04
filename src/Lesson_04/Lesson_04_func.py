import random
import string
import functools

def func_act(in_text:string, in_words:int, in_actions:tuple):
    space_plc = 0
    for i in range(1,in_words):
        space_plc = space_plc + random.randint(10, int(len(in_text) / in_words))
        in_text = in_text[:space_plc] + ' ' + in_text[space_plc:]
    

    for idx, itm in enumerate(in_text.split()):
        print(f"{idx+1}: {itm}")

    words_list = in_text.split()
    for i in range(in_words):
        match in_actions[i % len(in_actions)]:
            case 'upper':
                words_list[i] = words_list[i].upper()
            case 'reverse':
                words_list[i] = words_list[i][::-1]
            case 'double':
                words_list[i] = words_list[i] * 2
            case 'del_digits':
                words_list[i] = "".join(list(filter(lambda w: not w.isdigit(),words_list[i])))
                #words_list[i] = "".join(list(map(lambda w: '' if w.isdigit() else w, words_list[i] )))
            case 'del_even':
                words_list[i] = words_list[i][::2]
            case 'replace':
                words_list[i] = "".join(list(map(lambda w: 'Python' if w.isdigit() else w, words_list[i])))
            
    in_text = " ".join(words_list)

    for idx, itm in enumerate(in_text.split()):
        print(f"{idx+1}: {itm}")

n = 1000
n_word = 10
actions = ('upper','reverse','double','del_digits','del_even','replace')
text = ''.join([random.choice(string.ascii_letters + string.digits) for i in range(n)])

func_act(text, n_word, actions)
