from django.http import JsonResponse, Http404
from .models import Song

def song_audio(request, song_id):
    try:
        song = Song.objects.get(id=song_id)
        if not song.audio_url:
            return JsonResponse({'error': 'ไม่มีไฟล์เสียง'}, status=404)
        return JsonResponse({'audio_url': song.audio_url})
    except Song.DoesNotExist:
        raise Http404("เพลงไม่พบ")
