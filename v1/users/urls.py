from django.urls import path

from .views import *

urlpatterns = [
    path('', index, name='index'),
    path('signup/', signup, name='signup'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('profile/', profile, name='profile'),
    path('verify-email/<str:token>/', verify_email, name='verify_email'),
    path('forgot-password/', forgot_password, name='forgot_password'),
    path('reset-link/<str:token>/', reset_link, name='reset_link'),
    path('reset-password/<str:user_id>/<str:token>/', reset_password, name='reset_password'),
    path('about', about, name='about'),
    path('payment', payment, name='payment'),
    path('payment_modal', payment_modal, name='payment_modal'),
    path('profile', profile, name='profile'),
    path('toggle_favorite/<str:business_id>/', toggle_favorite, name='toggle_favorite'),
    path('favorites/', user_favorites, name='user_favorites'),

]
