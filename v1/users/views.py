from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.http import HttpResponseRedirect
from django.shortcuts import render, redirect

from decorators.post_decorator import post_method_required
from v1.users.services.user import UserServices

def index(request):
    return render(request, 'index.html')


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'users/signup.html', {'form': form})


@post_method_required
def login_view(request):
    """
        - call login_request service
        - catch the exception if occurs and displays message
        - on successful operation, redirect user to 'home' page
        """
    try:
        return UserServices.login_user(request)
    except Exception as ex:
        messages.error(request, ex)
        return HttpResponseRedirect(request.META.get('HTTP_REFERER'))


def logout_view(request):
    logout(request)
    return redirect('login')


def forgot_password(request):
    # Add forgot password functionality here
    return render(request, 'users/forgot_password.html')
