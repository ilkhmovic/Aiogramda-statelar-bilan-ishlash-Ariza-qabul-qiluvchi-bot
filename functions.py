
from aiogram import Bot , types
from aiogram.fsm.context import FSMContext

import states


async def start(message: types.Message, bot: Bot , state:FSMContext):
    await message.answer(f"Assalomu alaykum {message.from_user.full_name}!\nBotdan foydalanishni bilmasanggiz /help buyrugini yuboring.")

async def help(message: types.Message, bot: Bot):
    matn = '''
    <b> YORDAM </b>

    /start - Botni ishga tushurish
    /help - Yordam bo'limi
    /new - Yangi ariza yuborish
    /stop - Yuborilayotgan arizani bekor qilish

    '''
    await bot.send_message(message.from_user.id, matn, parse_mode='HTML')

async def new_command_answer(message:types.Message , bot:Bot , state:FSMContext):
    await message.answer("Isminggizni kiritng")
    await state.set_state(states.YangiAriza.name)

async def stop_command_answer_states(message:types.Message , bot:Bot , state:FSMContext):
    this_state = await state.get_state()
    print(this_state)
    print(type(this_state))
    if this_state == "None":
        await message.answer("Bekor qilish uchun ariza mavjud emas!")
    else:
        await state.clear()
        await message.answer("Joriy ariza bekor qilindi!")

async def YangiAriza_name(message:types.Message , bot:Bot , state:FSMContext):
    name =  message.text
    if len(name.split()) == 2:
        if not('0' in name or '1' in name or '2' in name or '3' in name or '4' in name or '5' in name or '6' in name or '7' in name or '8' in name or '9' in name ):
            await state.update_data(name = name)
            await state.set_state(states.YangiAriza.age)
            await message.answer("Yoshinggizni kiriting\nYosh faqat raqamlardan tashkil topadi\nMasalan:19")
        else:
            await message.answer("Ismda son qatnashmaydi")
    else:
        await message.answer("Ism yoki Familiya kiritilmagan")

async def YangiAriza_age(message:types.Message,bot:Bot,state:FSMContext):
    if message.text.isdigit():
        await state.update_data(age = message.text)
        await state.set_state(states.YangiAriza.phone)
        await message.answer("Endi telefon raqaminggizni kiriting\nMasalan:998941234567")
    else:
        await message.answer('Harflar ishtirok etmasin')
async def YangiAriza_phone(message:types.Message,bot:Bot,state:FSMContext):
    phone = message.text
    f = []
    for i in phone:
        f.append(i)
    if len(f) == 9 or len(f) == 12:
        if phone.isdigit():
            await state.update_data(phone = phone)
            await state.set_state(states.YangiAriza.jobs)
            await message.answer('Kasbinggiz nima?')

        else:
            await message.answer("Telefon raqami faqat raqamlardan tashkil topadi.")
    else:
        await message.answer("Telefon raqamini to'g'ri kiriting.")

async def YangiAriza_jobs(message:types.Message , bot:Bot , state:FSMContext):
    await state.update_data(jobs = message.text)
    await state.set_state(states.YangiAriza.goal)
    await message.answer("Maqsadinggizni kiriting:")

async def YangiAriza_goal(message:types.Message , bot:Bot , state:FSMContext):
    await state.update_data(goal = message.text)

    data = await state.get_data()

    name = data.get('name')
    age = data.get('age')
    phone = data.get('phone')
    jobs = data.get('jobs')
    goal = data.get('goal')
    if message.from_user.username:
        username = message.from_user.username
    else:
        username = 'username mavjud emas'
    xabar = (f"<b> YANGI ARIZA </b>\n\n"
             f"Ism : {name}\n"
             f"Yoshi : {age}da\n"
             f"Telefon raqami : +{phone}\n"
             f"Telegram username : @{username}\n"
             f"Kasbi : {jobs}\n"
             f"Maqsadi : {goal}\n"
             )

    await bot.send_message(8617573645 , xabar , parse_mode='HTML')
    await message.answer("Ma'lumotlaringgiz adminga yuborildi.")
    await state.clear()