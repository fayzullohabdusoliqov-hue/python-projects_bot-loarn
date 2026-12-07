from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

def main_board():
    btn1 = KeyboardButton(text="Get User")
    btn2 = KeyboardButton(text="Watch Money")
    btn3 = KeyboardButton(text="Watch Weather")
    btn4 = KeyboardButton(text="Watch Prayer")
    btn5 = KeyboardButton(text="Watch UZB")
    btn6 = KeyboardButton(text="Watch Flags")
    rmk = ReplyKeyboardMarkup(keyboard=[
        [btn1],
        [btn2, btn3],
        [btn4, btn5],
        [btn6]
    ], resize_keyboard=True)

    return rmk

def state_stop():
    btn1 = KeyboardButton(text="Stop")
    rmk = ReplyKeyboardMarkup(keyboard=[
        [btn1]
    ], resize_keyboard=True)

    return rmk