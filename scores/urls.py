# scores/urls.py
from django.urls import path
from . import views

app_name = 'scores'

urlpatterns = [
    path("", views.index, name="index"),
    path("predict/", views.predict_score, name="predict_score"),
    path("profile/", views.profile, name="profile"),
    
]




