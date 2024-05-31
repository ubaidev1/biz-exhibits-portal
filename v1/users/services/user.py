from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import HttpResponseRedirect
from django.urls import reverse

from v1.users.services.email_service import EmailServices
from v1.users.services.token import TokenService
from v1.users.validators import RequestValidators


class UserServices:
    @staticmethod
    def login_user(request):
        """
        - call validate_login to validate and authenticate request data
        - login user if credentials are valid otherwise raise an error
        - redirect user to 'index' page in case of successful login
        """
        user = RequestValidators.validate_login(request.POST)
        if user.is_active is False:
            EmailServices.send_email(user,
                                     TokenService.generate_token(request.META.get('HTTP_HOST'), user.id, user.email,
                                                                 path_name='verify-email'))
            messages.success(request, message="We have sent you a verification link, Please Verify Your Email First!")
            return HttpResponseRedirect(reverse('index'))
        login(request, user)
        messages.success(request, f'You are now logged in as {user.username}.')
        return HttpResponseRedirect(reverse('index'))

    @staticmethod
    def create_user(request):
        """
        """
        user = RequestValidators.validate_signup(request.POST)
        EmailServices.send_email(user, TokenService.generate_token(request.META.get('HTTP_HOST'), user.id, user.email,
                                                                   path_name='verify-email'))
        messages.success(request, message=f"Successful! Verify your email at {request.POST['email']}")
        return HttpResponseRedirect(reverse('users/login.html'))
