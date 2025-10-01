from django.db import models

class Song(models.Model):
    title = models.CharField(max_length=100)
    artist = models.CharField(max_length=50)
    album = models.CharField(max_length=100, blank=True, null=True)
    mood = models.CharField(max_length=20)
    genre = models.CharField(max_length=50)
    description = models.TextField()
    audio_url = models.URLField(blank=True, null=True)  # YouTube link
    cover_url = models.URLField(blank=True, null=True)  # YouTube thumbnail

    class Meta:
        unique_together = ('title', 'artist')
