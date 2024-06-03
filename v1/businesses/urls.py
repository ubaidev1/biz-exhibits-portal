from django.urls import path

from .views import *

urlpatterns = [
    path('business_listing/', business_listing, name='business_listing'),
]
