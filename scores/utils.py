import requests

def get_live_scores():
    url = "https://www.scorebat.com/embed/livescore/?token=MjI5Nzg4XzE3NTY2NDMyMDVfNTRkNjYzZWYwYTJhNzNmYTJlYTFiMTE1YTUzZjc1MzI2ZmM0MTEwMw=="
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            matches = []
            for item in data.get('response', []):
                matches.append({
                    'title': item.get('title'),
                    'competition': {'name': item.get('competition', {}).get('name', '')},
                    'date': item.get('date'),
                    'videos': item.get('videos', [])
                })
            if matches:
                return matches
    except Exception as e:
        print("API error:", e)

    # Fallback dummy data if API returns no matches
    return [
        {
            'title': 'Team A vs Team B',
            'competition': {'name': 'Premier League'},
            'date': '2025-08-31T15:00:00Z',
            'videos': [{'embed': 'https://www.youtube.com/watch?v=dQw4w9WgXcQ'}]
        },
        {
            'title': 'Team C vs Team D',
            'competition': {'name': 'La Liga'},
            'date': '2025-08-31T17:00:00Z',
            'videos': []
        },
    ]
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = []
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
