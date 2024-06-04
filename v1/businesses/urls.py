from django.urls import path

from .views import *

urlpatterns = [
    path('business_details', details, name='business_details'),
    path('favourites', favourites, name='favourites'),
    path('business_details/<str:pk>/', business_details, name='business_details'),
]
