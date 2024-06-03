from django.urls import path

from .views import *

urlpatterns = [
    path('business_listing/', business_listing, name='business_listing'),
    path('business_details', details, name='business_details'),
    path('favourites', favourites, name='favourites'),
    path('about', about, name='about'),
    path('payment_modal', payment_modal, name='payment_modal'),
    path('profile', profile, name='profile'),
    path('search', search, name='search'),
    path('tags', tags, name='tags'),

]
