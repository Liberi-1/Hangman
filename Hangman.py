import random
import os

def clear_screen():
    os.system('cls' if os.name=='nt' else 'clear')

def load_answers(filename="answers.txt"):
    categories = {}

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if ":" not in line:
                    continue

                category, answer = line.split(":", 1)
                category = category.strip()
                answer = answer.strip()

                if category == "" or answer == "":
                    continue

                if category not in categories:
                    categories[category]=[]

                categories[category].append(answer)

    except FileNotFoundError:
        print("Error: answers.txt not found.")
        return None

    return categories

def show_category():
    clear_screen()
    categories=load_answers()
    count=1
    for category in categories:
        print(f"{count}. {category} ({len(categories[category])} answers)")
        count+=1

def choose_category():
    categories=load_answers()
    count=len(categories)
    categories_list=list(categories.keys())
    while True:
        try:
            category_choice=int(input("\nEnter your choice: "))
            if category_choice in range(1,count+1):
                break
            else:
                print(f"No choice {category_choice}, Please type 1 ~ {count}!")
        except ValueError:
            print(f"That is not a number, Please type 1 ~ {count}!")
    return categories_list[category_choice-1]

def random_category():
    categories=load_answers()
    categories_list=list(categories.keys())
    return random.choice(categories_list)

def show_main_menu():
    clear_screen()
    print("Welcome to Hangman - Category Edition!")
    print("  1. Choose a Category")
    print("  2. Random Category")
    print("  3. Instructions")
    print("  4. Quit")

def menu_choose():
    while True:
        try:
            choice=int(input("Enter your choice: "))
            if choice in range(1,5):
                break
            else:
                print(f"No choice {choice}, Please type 1 ~ 4!")
        except ValueError:
            print(f"That is not a number, Please type 1 ~ 4!")
            
    return choice

def draw_hangman(life=9):
    if life==8:
        row1="  |      "
        row2="  |      "
        row3="  |      "
        row4="  |      "
        row5="  |      "
        row6="  |      "
        row7="========="
    elif life==7:
        row1="  +---+  "
        row2="  |      "
        row3="  |      "
        row4="  |      "
        row5="  |      "
        row6="  |      "
        row7="========="
    elif life==6:
        row1="  +---+  "
        row2="  |   |  "
        row3="  |      "
        row4="  |      "
        row5="  |      "
        row6="  |      "
        row7="========="
    elif life==5:
        row1="  +---+  "
        row2="  |   |  "
        row3="  |   0  "
        row4="  |      "
        row5="  |      "
        row6="  |      "
        row7="========="
    elif life==4:
        row1="  +---+  "
        row2="  |   |  "
        row3="  |   0  "
        row4="  |   |  "
        row5="  |      "
        row6="  |      "
        row7="========="
    elif life==3:
        row1="  +---+  "
        row2="  |   |  "
        row3="  |   0  "
        row4="  |  /|  "
        row5="  |      "
        row6="  |      "
        row7="========="
    elif life==2:
        row1="  +---+  "
        row2="  |   |  "
        row3="  |   0  "
        row4="  |  /|\\ "
        row5="  |      "
        row6="  |      "
        row7="========="
    elif life==1:
        row1="  +---+  "
        row2="  |   |  "
        row3="  |   0  "
        row4="  |  /|\\ "
        row5="  |  /   "
        row6="  |      "
        row7="========="
    elif life==0:
        row1="  +---+  "
        row2="  |   |  "
        row3="  |   0  "
        row4="  |  /|\\ "
        row5="  |  / \\ "
        row6="  |      "
        row7="========="
    else:
        row1="         "
        row2="         "
        row3="         "
        row4="         "
        row5="         "
        row6="         "
        row7="========="

    row=[row1,row2,row3,row4,row5,row6,row7]
    return row

def game():
    while True:
        categories=load_answers()
        if categories is None:
            return
        if not categories:
            print("No categories found in answers.txt.")
            return
        show_main_menu()
        choice=menu_choose()
        if choice==1 or choice==2:
            if choice==1:
                show_category()
                category_choice=choose_category()
            elif choice==2:
                category_choice=random_category()

            clear_screen()
            category_name=category_choice
            for category in categories:
                if category_choice==category:
                    category_choice=[]
                    for value in categories[category]:
                        category_choice.append(value)
            answer=random.choice(category_choice)

            ans_sheet=[]
            ans_not_guess=[]
            ans_guessed=[]

            for ch in answer:
                if ch==" ":
                    ans_sheet.append(" ")
                else:
                    ans_sheet.append("_")
            incorrect_guesses=""
            content_incorrect=f"Incorrect guesses: {incorrect_guesses}"

            hint_count=1
            life=9
            hint=False

            while True:
                row=draw_hangman(life)
                clear_screen()
                print(f"life: {life}")
                if hint==True:
                    print(f"Hint: the letter '{guess}' has been revealed. You lost a life.")
                hint=False
                print(f"{row[0]}       category: {category_name}")
                print(f"{row[1]}       ")
                print(f"{row[2]}       ",end='')

                for i in ans_sheet:
                    print(i,end=' ')
                print(f"\n{row[3]}       ")

                if hint_count==0 or life<=1:
                    hint_condition="no"
                else:
                    hint_condition="yes (enter ? to use it)"
                    
                print(f"{row[4]}       {content_incorrect}",end='')
                print(f"\n{row[5]}       Hint available: {hint_condition}")
                print(f"{row[6]}")

                if life==0:
                    break

                if "_" not in ans_sheet:
                    break

                while True:
                    guess=input("Enter your guess: ").strip()
                    if guess.isalpha() or guess=="?":
                        if len(guess)>1:
                            print("Invalid input: enter exactly one character.")
                        elif guess=="?" and hint_count==0:
                            print("No hint available: you have already used your hint.")
                        elif guess=="?" and life==1:
                            print("No hint available: you need more than 1 life to use a hint.")
                        elif guess in ans_guessed:
                            print("You already guessed that letter.")
                        else:
                            break
                    else:
                        print("Invalid guess: enter a letter or ? for a hint.")

              
                if guess=="?" and hint_count==1 and life!=1:
                    hint=True
                    life-=1
                    hint_count-=1
                    for i in answer:
                        if i not in ans_sheet:
                            ans_not_guess.append(i)
                    guess=random.choice(ans_not_guess)

                if guess.lower() in answer.lower():
                    i=0
                    for ch in answer:
                        if guess.lower()==ch or guess.upper()==ch:
                            ans_sheet[i]=ch
                            ch_lower,ch_upper=ch.lower(),ch.upper()
                            ans_guessed.append(ch_lower)
                            ans_guessed.append(ch_upper)
                        i+=1
                else:
                    incorrect_guesses=guess
                    guess_lower,guess_upper=incorrect_guesses.lower(),incorrect_guesses.upper()
                    ans_guessed.append(guess_lower)
                    ans_guessed.append(guess_upper)
                    life-=1
                    content_incorrect+=f" {incorrect_guesses}"
                
            
            if life==0:
                print(f"You lose! The answer was {answer}")
            else:
                print(f"You win! The answer was {answer}")
            print("")

            input("Press Enter to return to the main menu...")
            continue

        elif choice==3:
            print("""Goal of the game
Hangman is a letter-guessing game. A word or phrase is chosen at random from a category, and you must guess the hidden letters before the hangman picture is completed. The category of the current answer is always shown on the screen to help you.
 
Lives and the hangman picture
You have 9 lives. Each time you guess a letter that is not in the answer, you lose 1 life, and one more part of the hangman picture is drawn. The parts are added in this order: the upright pillar, the top bar, the rope, the head, the body, the left arm, the right arm, the left leg, and the right leg. If you lose all 9 lives before revealing the whole answer, you lose the game.
 
How the answer is shown
Unrevealed letters are shown as blank spaces. When you guess a letter correctly, every occurrence of that letter in the answer is revealed in the correct position. Spaces between words are shown from the start and never need to be guessed. Guesses are not case-sensitive: “s” and “S” are treated as the same letter.
 
Making a guess
Enter one letter at a time at the Enter your guess: prompt.
• If the letter is in the answer, it is revealed in all correct positions.
• If the letter is not in the answer, it is added to the Incorrect guesses list, and you lose 1 life.
• If the guess is invalid, you will be told why and asked to guess again. An invalid guess does not cost a life. A guess is invalid if:
	• you enter more than one character;
	• the character is not a letter;
	• you have already guessed that letter;
	• you ask for a hint when a hint is not allowed. 
Using a hint
You may use a hint once per game by entering ?. A hint reveals one random hidden letter and all of its occurrences in the answer, but it costs 1 life. A hint is only allowed if it has not already been used and you have more than 1 life remaining, because a hint can never cause you to lose the game. If a hint is not allowed, entering ? is an invalid guess: you will be told why, you will not lose a life, and you will be asked to guess again. The screen shows whether a hint is still available with Hint available: yes or Hint available: no.
 
Reading the screen
• Category: shows the category of the current answer.
• The line with letters and blanks shows the current state of the answer.
• Incorrect guesses: shows the letters you have already guessed incorrectly.
• Hint available: shows whether you can still use a hint.
• The hangman picture shows how many lives you have lost.
• Enter your guess: is the prompt for your next guess. 
Menu
• Choose a Category lets you choose a category. The menu shows each category and how many answers it contains.
• Random Category chooses a random category and then a random answer from that category.
• Instructions shows this help text.
• Quit exits the game. 
If you enter an invalid menu option, you will be asked to enter your choice again.
 
Winning and losing
You win when every letter in the answer has been revealed. You lose when you have lost all 9 lives. When the game ends, the result and the full answer will be shown. After that, the main menu will be displayed again. """)
            input("\nPress enter to return to the main menu...")
            continue
        else:
            break

if __name__=="__main__":
    game()