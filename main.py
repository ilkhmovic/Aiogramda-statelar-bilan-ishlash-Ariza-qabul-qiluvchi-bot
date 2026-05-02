from aiogram import Bot , Dispatcher , types
from asyncio import run
from aiogram.filters import Command
from aiogram.types import BotCommand

import states
from functions import (start , help , new_command_answer , stop_command_answer_states ,
                       YangiAriza_name,YangiAriza_age,YangiAriza_phone , YangiAriza_jobs, YangiAriza_goal)


token = ''
dp = Dispatcher()

async def start_answer(bot:Bot):
    await bot.send_message(7798312047 , "Bot ishga tushdi!")


async def shutdown_answer(bot:Bot):
    await bot.send_message(7798312047 , "Bot to'xtatildi")
async def start_bot():

    dp.startup.register(start_answer)
    dp.message.register(start , Command('start'))
    dp.message.register(new_command_answer , Command('new'))
    dp.message.register(stop_command_answer_states , Command('stop'))
    dp.message.register(help , Command('help'))
    dp.message.register(YangiAriza_name , states.YangiAriza.name)
    dp.message.register(YangiAriza_age,states.YangiAriza.age)
    dp.message.register(YangiAriza_phone, states.YangiAriza.phone)
    dp.message.register(YangiAriza_jobs , states.YangiAriza.jobs)
    dp.message.register(YangiAriza_goal , states.YangiAriza.goal)
    dp.shutdown.register(shutdown_answer)
    bot = Bot(token)
    await bot.set_my_commands([
        BotCommand(command='/start' , description='Botni ishga tushurish'),
        BotCommand(command='/help' , description='Yordam'),
        BotCommand(command='new' , description='Yangi ariza'),
        BotCommand(command='/stop' , description='Arizani bekor qilish')
    ])
    await dp.start_polling(bot , polling_timeout=1)

run(start_bot())