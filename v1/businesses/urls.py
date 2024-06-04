from django.urls import path

from .views import *

urlpatterns = [
    path('business_listing/', business_listing, name='business_listing'),
    path('business_details', details, name='business_details'),
    path('favourites', favourites, name='favourites'),
    path('search', search, name='search'),
    path('tags', tags, name='tags'),
    path('business_details/<str:pk>/', business_details, name='business_details'),
]
