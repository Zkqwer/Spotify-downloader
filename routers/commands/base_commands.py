from aiogram import Router, types
from aiogram.filters import CommandStart, Command
from aiogram.utils.formatting import Text, Bold
from aiogram.enums import ChatAction
from aiogram.utils.chat_action import ChatActionSender
from database.database import db

router = Router(name=__name__)


@router.message(CommandStart())
async def cmd_start(message: types.Message):
    action_sender = ChatActionSender(bot=message.bot,
                                     chat_id=message.chat.id,
                                     action=ChatAction.TYPING)
    async with action_sender:
        content = Text(
            'Привет, ', Bold(message.from_user.full_name),', ',
            'я бот который отправит тебе информацию о треке, а также сам трек для скачивания\n\n'
            'Для дальнейшего взаимодействия с ботом, просто отправьте ссылку на трек из spotify\n\n'
        )
        await message.answer(
            **content.as_kwargs()
        )
