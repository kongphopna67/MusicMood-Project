from django.urls import path
from . import views

from django.urls import path
from . import api_views
urlpatterns = [
    path('', views.search_song, name='search_song'),
]
