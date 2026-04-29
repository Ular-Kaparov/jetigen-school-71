from django.urls import path
from .views import home, teachers, rewards, contacts, reviews, gallery, mission

urlpatterns = [
    path('', home, name='home'),
    path('teachers/', teachers, name='teachers'),
    path('mission/', mission, name='mission'),
    path('rewards/', rewards, name='rewards'),
    path('contacts/', contacts, name='contacts'),
    path('reviews/', reviews, name='reviews'),
    path('gallery/', gallery, name='gallery'),
]