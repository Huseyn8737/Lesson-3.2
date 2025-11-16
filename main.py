# try:
#     x=10/0
# except ZeroDivisionError:
#     print("Can't divide number by zero!")


# try:
#     num=int(input("Enter the number: "))
#     result=10/num
# except ZeroDivisionError:
#     print("Can't divide number by zero!")
# except ValueError:
#     print("You must enter the number!")
# except Exception as e:
#     print(f"There is an error {e}")


# import random
#
# def guess_number():
#     number=random.randint(1,10)
#     print("Please guess the number between 1 and 10")
#     while True:
#         try:
#             guess=int(input("Enter the number: "))
#             if guess<number:
#                 print("Write higher number!")
#             elif guess>number:
#                 print("Write lower number!")
#             else:
#                 print(f"Congratulations! The right is {number}")
#                 break
#         except ValueError:
#             print("You must enter the number!")
#
# guess_number()


import random

def riddle_game():

    riddles={
        "Bazardan aldım bir dənə, evə gəldim min dənə":"Nar",
        "Ayağı rezin, yeməyi benzin":"Maşın",
        "4 ayağı var yerimir":"Stul",
        "Adı var özü yox":"Söz",
        "Nə evdədir, nə çöldə, nə yerdədir, nə göydə.":"Pəncərə"
        }

    print("Welcome to the riddle game!")
    i=0
    while i<5:
        i+=1
        riddle = random.choice(list(riddles.keys()))
        right_answer = riddles[riddle]
        print(f"Riddle: {riddle}")
        while True:
            try:
                answer = input("Enter your answer: ").strip()
                if answer.lower() == right_answer.lower():
                    print("Congratulations!")
                    break
                else:
                    raise ValueError("Wrong answer!")
            except Exception as e:
                print(e)
riddle_game()