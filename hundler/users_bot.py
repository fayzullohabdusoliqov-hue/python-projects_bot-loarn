from aiogram import Router, F, types
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from state.user import UserState
from keyboard.default_keyboard import state_stop, main_board

router = Router()
@router.message(F.text == "Get User")
async def user(message: types.Message, state: FSMContext):
    await message.answer(text="Ismingizni kiriting:", reply_markup=state_stop())
    await state.set_state(UserState.name)

@router.message(StateFilter("*"), F.text == "Stop")
async def stop_state(message: types.Message, state: FSMContext):
    await message.answer(text="Stop", reply_markup=main_board())
    await state.clear()

@router.message(StateFilter(UserState.name))
async def user_name(message: types.Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer(text="Yoshingizni kiriting:")
    await state.set_state(UserState.age)

@router.message(StateFilter(UserState.age))
async def user_age(message: types.Message, state: FSMContext):
    await state.update_data(age=message.text)
    await message.answer(text="Addressingizni kiriting:")
    await state.set_state(UserState.address)

@router.message(StateFilter(UserState.address))
async def user_address(message: types.Message, state: FSMContext):
    data = await state.get_data()
    name = data.get('name')
    age = data.get('age')
    address = message.text

    await state.clear()
    await message.answer(f"""Ismingiz: {name},
Yoshingiz: {age},
Addressingiz: {address}""")