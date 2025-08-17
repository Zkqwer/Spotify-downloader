from settings import config
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import yt_dlp
from youtube_search import YoutubeSearch
import datetime
from database import database as db
import eyed3


client_id = config.SPOTIPY_CLIENT_ID
client_secret = config.SPOTIPY_CLIENT_SECRET
client_credentials_manager = SpotifyClientCredentials(client_id=client_id, client_secret=client_secret)
sp = spotipy.Spotify(client_credentials_manager=client_credentials_manager)


class Song:
    def __init__(self, link):
        try:
            self.spotify = sp.track(link)
            self.track_id = self.spotify.get('id')
            self.list_artists = self.spotify.get('artists')
            self.artist_name = ', '.join([artist.get('name') for artist in self.list_artists])
            self.images = self.spotify.get('album').get('images')[0].get('url')
            self.track_name = self.spotify.get('name')
            self.date = self.spotify.get('album').get('release_date')
            if len(self.date) > 4:
                self.date = f'{self.date[8:]}.{self.date[5:7]}.{self.date[:4]}'
            self.duration = int(self.spotify.get('duration_ms'))
            self.file = f'{self.artist_name} - {self.track_name}'
            self.path = f'songs/{self.file}.mp3'
        except spotipy.exceptions.SpotifyException as e:
            print(f"Error initializing track: {e}")
            self.spotify = None

    def convert_time_duration(self):
        target_datetime_ms = self.duration
        base_datetime = datetime.datetime(year=1900, month=1, day=1)
        delta = datetime.timedelta(milliseconds=target_datetime_ms)
        return base_datetime + delta

    def yt_link(self):
        if not self.spotify:
            return None

        query = f"{self.artist_name} {self.track_name} official audio"
        results = YoutubeSearch(query, max_results=5).to_dict()
        time_duration = self.convert_time_duration()
        yt_url = None

        for yt in results:
            yt_time = yt["duration"]
            try:
                if yt_time.count(':') == 1:
                    yt_time = datetime.datetime.strptime(yt_time, '%M:%S')
                elif yt_time.count(':') == 2:
                    yt_time = datetime.datetime.strptime(yt_time, '%H:%M:%S')
                else:
                    print(f"Unexpected duration format: {yt_time}")
                    continue

                difference = abs((yt_time - time_duration).total_seconds())
                if difference <= 3:
                    yt_url = yt['url_suffix']
                    break
            except ValueError as e:
                print(f"Error parsing duration: {yt_time} - {e}")
                continue

        if yt_url is None:
            return None

        return f"https://www.youtube.com/{yt_url}"

    async def yt_download(self):
        if not self.spotify:
            return

        yt_link = self.yt_link()
        if yt_link is None:
            return

        options = {
            'format': 'bestaudio/best',
            'keepvideo': False,
            'outtmpl': f'songs/{self.file}',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '320',
            }],
            'ffmpeg_location': "C:/Program Files (x86)/ffmpeg/bin/ffmpeg.exe",
        }

        try:
            with yt_dlp.YoutubeDL(options) as ydl:
                ydl.download([yt_link])
                minutes = round(self.duration // 60000)
                seconds = round((self.duration / 1000) % 60)
                audio_file = eyed3.load(self.path).tag
                audio_file.artist = self.artist_name
                audio_file.title = self.track_name
                audio_file.album_artist = self.artist_name
                audio_file.save()
                await db.add_song(
                    song_name=self.track_name,
                    artists=self.artist_name,
                    date_created=self.date,
                    duration=f'{minutes}:{"0"+str(seconds) if seconds < 10 else seconds} min',
                    song_pic_id=self.images,
                    song_id=self.track_id,
                    song_file=self.path
                )
        except Exception as e:
            print('Error downloading song:', e)

