from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import HttpResponseRedirect
from django.urls import reverse

from v1.users.validators import RequestValidators


class UserServices:
    @staticmethod
    def login_user(request):
        """
        - call validate_login to validate and authenticate request data
        - login user if credentials are valid otherwise raise an error
        - redirect user to 'home' page in case of successful login
        """
        user = RequestValidators.validate_login(request.POST)
        login(request, user)
        messages.success(request, f'You are now logged in as {user.username}.')
        return HttpResponseRedirect(reverse('index'))
