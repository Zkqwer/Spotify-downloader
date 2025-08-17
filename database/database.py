import sqlite3

db = sqlite3.connect('X:/Projects/spotify_dl_bot/database/songs.db')
cursor = db.cursor()


async def delete_tables():
    with db:
        cursor.execute("DROP TABLE IF EXISTS songs_info")


async def create_tables():
    with db:
        cursor.execute('''CREATE TABLE IF NOT EXISTS songs_info(
        song_name TEXT,
        artists TEXT,
        date_created TEXT,
        duration TEXT,
        song_pic_id TEXT,
        song_id TEXT,
        song_file TEXT
        )
        ''')


async def add_song(song_name, artists, date_created, duration, song_pic_id, song_id, song_file):
    with db:
        cursor.execute(
            'INSERT INTO songs_info ('
            'song_name,'
            'artists,'
            'date_created,'
            'duration,'
            'song_pic_id,'
            'song_id,'
            'song_file) VALUES (?, ?, ?, ?, ?, ?, ?)',
            (song_name, artists, date_created, duration, song_pic_id, song_id, song_file)
        )
        print(f"Song added to DB: {song_name}, {artists}, {song_id}")


async def get_song_info(song_id):
    with db:
        cursor.execute("SELECT * FROM songs_info WHERE song_id = ?", (song_id,))
        result = cursor.fetchone()
        print(f"Song info retrieved: {result}")
        return result


async def get_song(song_id):
    with db:
        cursor.execute("SELECT song_file FROM songs_info WHERE song_id = ?", (song_id,))
        result = cursor.fetchone()
        print(f"Song file path retrieved: {result}")
        return result[0]
