import functools

from django.contrib import messages
from django.http import HttpResponseRedirect


def post_method_required(view_func):
    """
        This decorator ensures that the current request
        is a post request or not.
    """

    @functools.wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.method == "POST":
            messages.error(request, f"'{request.method}' request method not allowed")
            return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
        return view_func(request, *args, **kwargs)

    return wrapper
