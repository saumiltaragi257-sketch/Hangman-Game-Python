
# HANGMAN GAME 


def is_word_guessed(secret_word, letters_guessed): # Function to check whether full word is guessed
    for secret_ch in secret_word:
        flag = 1
        for guessed_ch in letters_guessed:
            if secret_ch == guessed_ch:
                flag = 0
                break
        if flag == 1:
            return False
    return True

def get_guessed(secret_word, letters_guessed): # Function to display guessed letters 
    word = ""
    for secret_ch in secret_word :
        if secret_ch not in letters_guessed:
            word = word + "_ "
        else:
            word = word + secret_ch
    return word
def get_available_letter(letters_guessed): # Function to  display available letters
    
    alpha="abcdefghijklmnopqrstuvwxyz"
    str = ""
    for ch in alpha:
        if ch  not in letters_guessed:
            str = str + ch 
    return ("available letters : ", str) 
def hangman(secret_word): # Main hangman game
    
    l = len(secret_word)
    print("WELCOME TO THE GAME : ")
    print("I am thinking of a word which is",l,"letters long")
    print("You have 6 guesses")
    print("Available letters : abcdefghijklmnopqrstuvwxyz")
    print("----------------------------------------------")
    guess_remaining = 6
    letters_guessed = []
    while(is_word_guessed(secret_word,letters_guessed) == False and guess_remaining>0):
        print("you have",guess_remaining,"guess remaining")
        print(get_available_letter(letters_guessed))
        wd = input("enter a  letter : ")
        wd=wd.lower()
        if(wd.isalpha() and len(wd)==1):
            if(wd in letters_guessed):
                print("letter already guessed")
                print("--------------------------------------")
                continue
            else:
                letters_guessed.append(wd)
        else:
            print("invalid character , please enter only alphabets,and only one character at atime")
            continue
        if(wd in secret_word):
            print("good guess : ",get_guessed(secret_word,letters_guessed))
            print("--------------------------------------")
        else:
            print("oops ! wrong guess",get_guessed(secret_word,letters_guessed))
            print("--------------------------------------")
            if(wd in "aeiou"):
                guess_remaining = guess_remaining - 2 
            else:
                guess_remaining = guess_remaining - 1 
    if(is_word_guessed(secret_word,letters_guessed)==True):
        print("congratulations !!!! you wonn")
        score = l * guess_remaining
        print("Your score is :",score)
    else:
        print("sorry ! you lost ")
        print("The secret word was :",secret_word)
        
sec_wd = "apple"
hangman(sec_wd)





