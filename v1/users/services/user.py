from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse

from v1.users.db_actions.token import TokenActions
from v1.users.db_actions.user import UserActions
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
        if user.is_verified is False:
            EmailServices.send_email(user,
                                     TokenService.generate_token(request.META.get('HTTP_ORIGIN'), user.id, user.email,
                                                                 path_name='verify-email'))
            messages.success(request, message="We have sent you a verification link, Please Verify Your Email First!")
            return HttpResponseRedirect(reverse('login'))
        login(request, user)
        messages.success(request, f'You are now logged in as {user.email}.')
        if user.subscribed:
            return HttpResponseRedirect(reverse('index'))
        else:
            return HttpResponseRedirect(reverse('payment'))

    @staticmethod
    def create_user(request):
        """
        """
        user = RequestValidators.validate_signup(request.POST)
        EmailServices.send_email(user, TokenService.generate_token(request.META.get('HTTP_ORIGIN'), user.id, user.email,
                                                                   path_name='verify-email'))
        messages.success(request, message=f"Successful! Verify your email at {request.POST['email']}")
        return HttpResponseRedirect(reverse('login'))

    @staticmethod
    def verify_email(token):
        """
        """
        user_id = TokenService.verify_token(token, time=300)
        user = UserActions.get_user(pk=user_id)
        TokenActions.delete_token(token)
        UserActions.activate_user(user)
        UserActions.verified_user(user)
        return HttpResponseRedirect(reverse('login'))

    @staticmethod
    def forgot_password(request):
        email = request.POST.get('email')
        user = UserActions.get_user(email=email)
        EmailServices.send_email(user, TokenService.generate_token(request.META.get('HTTP_ORIGIN'), user.id, user.email,
                                                                   path_name='reset-link'),
                                 template_name='emails/forget_password.html', subject="Reset Password")
        messages.success(request, message=f"Password Change Link Has Been Sent To Your Email at {email}")
        return HttpResponseRedirect(reverse('index'))

    @staticmethod
    def reset_link(request, token):
        user_id = TokenService.verify_token(token, time=300)
        user = UserActions.get_user(pk=user_id)
        return render(request, 'users/reset_password.html', context={'user_id': user.id, 'token': token})

    @staticmethod
    def reset_password(request, token, user_id):
        password = request.POST.get('password')
        user = UserActions.get_user(pk=user_id)
        UserActions.set_user_password(user, password)
        TokenActions.delete_token(token)
        messages.info(request, 'Password has updated Successfully!')
        return HttpResponseRedirect(reverse(viewname='login'))
