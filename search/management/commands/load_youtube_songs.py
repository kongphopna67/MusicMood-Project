import requests
from django.core.management.base import BaseCommand
from search.models import Song

class Command(BaseCommand):
    help = 'Load tracks from a YouTube Playlist (manual API)'

    API_KEY = 'AIzaSyBsSLzZqRmQaDEB7bE9pXNuaSufAHJNFt4'
    PLAYLIST_ID = 'PLgGTWgygFO-EgC-IbUJfkakYmRW6duX_s'  # <-- เปลี่ยนเป็น Playlist ของคุณ
    DEFAULT_GENRE = 'song'
    DEFAULT_MOOD = 'สนุก'

    def handle(self, *args, **kwargs):
        url = f'https://www.googleapis.com/youtube/v3/playlistItems?part=snippet&maxResults=50&playlistId={self.PLAYLIST_ID}&key={self.API_KEY}'
        count_loaded = 0

        while url:
            r = requests.get(url)
            data = r.json()

            if 'items' not in data:
                self.stdout.write(self.style.ERROR(f"Error fetching tracks: {data}"))
                break

            for item in data['items']:
                snippet = item['snippet']
                title = snippet.get('title', 'Unknown')
                video_id = snippet['resourceId']['videoId']
                youtube_url = f'https://www.youtube.com/watch?v={video_id}'
                artist = snippet.get('videoOwnerChannelTitle', 'Unknown')  # ช่องเจ้าของวิดีโอ
                description = snippet.get('description', '')

                Song.objects.update_or_create(
                    title=title,
                    artist=artist,
                    defaults={
                        'mood': self.DEFAULT_MOOD,
                        'genre': self.DEFAULT_GENRE,
                        'audio_url': youtube_url,
                        'cover_url': snippet.get('thumbnails', {}).get('default', {}).get('url', ''),
                        'description': description
                    }
                )
                count_loaded += 1

            # pagination: ถ้ามี nextPageToken
            next_token = data.get('nextPageToken')
            if next_token:
                url = f'https://www.googleapis.com/youtube/v3/playlistItems?part=snippet&maxResults=50&pageToken={next_token}&playlistId={self.PLAYLIST_ID}&key={self.API_KEY}'
            else:
                url = None

        self.stdout.write(self.style.SUCCESS(f'{count_loaded} YouTube songs loaded successfully!'))
