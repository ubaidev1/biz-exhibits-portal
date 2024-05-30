import functools

from django.contrib import messages
from django.shortcuts import render


def authentication_required(view_func):
    """
        This decorator ensures that a user is logged in,
        if a user is not logged in, the user will get redirected to
        signin page.
    """

    @functools.wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated:
            return view_func(request, *args, **kwargs)
        return render(request, 'users/login.html')

    return wrapper
