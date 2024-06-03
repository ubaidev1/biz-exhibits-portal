from django.urls import path, include

urlpatterns = [
    path('', include('v1.users.urls')),
    path('', include('v1.businesses.urls')),
]
