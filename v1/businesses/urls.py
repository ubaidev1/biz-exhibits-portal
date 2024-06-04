from django.urls import path

from .views import *

urlpatterns = [
    path('business_details/<str:pk>/', business_details, name='business_details'),
]
