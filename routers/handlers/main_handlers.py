from aiogram import Router, types
from aiogram.types import FSInputFile
from aiogram.enums import ChatAction
from aiogram.utils.chat_action import ChatActionSender
import settings
import database.database as db
import main.main as main_func


router = Router(name=__name__)


@router.message()
async def film_info(message: types.Message):
    action_sender = ChatActionSender(bot=message.bot,
                                     chat_id=message.chat.id,
                                     interval=2,
                                     action=ChatAction.UPLOAD_VOICE)
    with open('wordlist.txt', 'r', encoding="utf-8") as check:
        zalupa = check.readlines()
        if any(elem + '\n' in zalupa for elem in message.text.lower().split()):
            await message.answer('не ругайся(')
        else:
            if message.text.startswith("https://open.spotify.com/track/"):
                async with action_sender:
                    song = main_func.Song(message.text)
                    await song.yt_download()
                    song_id = message.text[31:53]
                    song_info = await db.get_song_info(song_id=song_id)

                    if song_info:
                        await message.answer_photo(photo=song_info[4],
                                                   caption=f'{song_info[1]} - {song_info[0]} ({song_info[3]})\n'
                                                           f'release date - {song_info[2]}')
                        await message.answer_audio(audio=FSInputFile(await db.get_song(song_id=song_id)))
                    else:
                        await message.answer("к сожалению у меня нету информации об этом треке")

            elif message.text.startswith("https://open.spotify.com/album/"):
                await message.answer('к сожалению я еще не умею работать с альбомами')
                await message.answer_sticker(sticker='CAACAgIAAxkBAAEMXb9mes2OHRsTQiUDxqTUyCeCcl5VugAC2UAAAqlRCElnNlYamymXOTUE')
            elif message.text.startswith('https://open.spotify.com/playlist/'):
                await message.answer('к сожалению я еще не умею работать с плейлистами')
                await message.answer_sticker(sticker='CAACAgIAAxkBAAEMXb9mes2OHRsTQiUDxqTUyCeCcl5VugAC2UAAAqlRCElnNlYamymXOTUE')
            else:
                await message.answer("пожалуйста отправь мне ссылку на трек")
