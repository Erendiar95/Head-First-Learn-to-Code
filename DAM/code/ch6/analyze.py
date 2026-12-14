import ch1text

def count_sentences(text):
    count = 0
    
    terminals = '.;?!'

    for char in text:

        if char in terminals: # "in" quiere decir "está contenido en" (si los carácteres están contenidos dentro de los terminals...)
            count = count + 1
            
    return count

##    for char in text:
##        if char == '.' or char == ';' or char == '?' or char == '!':
##            count = count + 1
##    return count

def compute_readability(text):
    total_words = 0
    total_sentences = 0
    total_syllables = 0
    score = 0

##    print(text)

    words = text.split()
    total_words = len(words)
    total_sencences = count_sentences(text)
##    print(words)
    
    print(total_words, 'words')
    print(total_sencences, 'sentences')

    
compute_readability(ch1text.text)
