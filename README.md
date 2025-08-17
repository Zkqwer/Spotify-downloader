# Spotify track downloader in telegram bot

I wrote the code for this bot back in 2024

> but I forgot to upload it to GitHub

And now I can't even check how it works normally because YouTube is blocked in my country and Spotify also doesn't work normally.

I couldn't check it normally even through a VPN, so there may be errors in its operation.

But at the time of its creation it worked correctly.

---

## This bot works with the help of the official library of Spotify and Youtube Searcher

### The logic of the bot:

- The user sends the bot a link to a track from Spotify
- Via spotipy you get all the information about the track
- Using this information, a request is formed using Youtube_Search and the most suitable track from YouTube is found
- The track is downloaded using yt_dlp and converted via ffmpeg
- The user is sent information about the track with cover art and then the track itself is sent in a separate message
- The user is happy, listens, and saves for later :)

### Example of work:

![example](/example1.png)

![example](/example2.png)