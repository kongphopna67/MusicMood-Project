from django.shortcuts import render
from django.db.models import Q
from .models import Song

def search_song(request):
    query = request.GET.get('q', '').strip()
    mood_chips = ['ฟังสบาย', 'เศร้า', 'สนุก',]

    results = Song.objects.all()
    if query:
        results = results.filter(
            Q(title__icontains=query) |
            Q(artist__icontains=query) |
            Q(mood__icontains=query)
        )

    context = {
        'query': query,
        'results': results,
        'mood_chips': mood_chips
    }
    return render(request, 'search/search.html', context)
