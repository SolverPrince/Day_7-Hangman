import random
import Day_7_Hangman_art
print(Day_7_Hangman_art.logo)
Total_chance=7

word=["apple","banana","grapes","orange","caterpillar"]
chosen_word=random.choice(word)
print(chosen_word)
str="_"
for i in range(len(chosen_word)):
    str+="_"
print(str)

is_game_over=False
lst=[]
while not  is_game_over:
    display=""
    user_char=input("Guess the character")
    for i in chosen_word:
        if i==user_char:
            display+=i
            lst.append(i)
        elif i in lst:
            display+=i
        else:
            display+="_"
    print(display)

    if user_char not in chosen_word:
        Total_chance-=1
        print(Day_7_Hangman_art.stages[Total_chance])


    if "_" not in display or  Total_chance==0:
        is_game_over=True
