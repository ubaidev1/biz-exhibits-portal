from django.contrib import messages
from django.contrib.auth import logout
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import HttpResponseRedirect
from django.shortcuts import render, redirect
from django.urls import reverse

from businesses.models import Tag
from decorators import authentication_required
from v1.businesses.db_actions.business import BusinessActions
from v1.users.services.user import UserServices


def index(request):
    queryset = BusinessActions.get_businesses()
    query = request.GET.get('q')
    if query:
        queryset = queryset.filter(Q(company_name__icontains=query) | Q(tag__name__icontains=query))
    selected_tags = request.POST.getlist('tag')
    if selected_tags:
        tag_objects = Tag.objects.filter(name__in=selected_tags)
        queryset = queryset.filter(tag__in=tag_objects).distinct()
        print(queryset.count())

    paginator = Paginator(queryset, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    tag_obj = Tag.objects.all()
    return render(request, 'index.html', {'page_obj': page_obj, 'tag_obj': tag_obj})


def signup(request):
    try:
        if request.method == 'POST':
            return UserServices.create_user(request)
        return render(request, template_name='users/signup.html')
    except Exception as ex:
        messages.error(request, ex)
        return HttpResponseRedirect(request.META.get('HTTP_REFERER'))


def verify_email(request, token: str):
    try:
        return UserServices.verify_email(token)
    except Exception as ex:
        messages.error(request, ex)
        return HttpResponseRedirect(request.META.get('HTTP_REFERER'))


def login_view(request):
    """
    - call login_request service
    - catch the exception if occurs and displays message
    - on successful operation, redirect user to 'home' page
    """
    try:
        if request.method == 'POST':
            return UserServices.login_user(request)
        return render(request, template_name='users/login.html')
    except Exception as ex:
        messages.error(request, ex)
        return HttpResponseRedirect(request.META.get('HTTP_REFERER'))


def logout_view(request):
    logout(request)
    messages.success(request, message='You are now logged out.')
    return redirect('login')


def forgot_password(request):
    try:
        if request.method == 'POST':
            return UserServices.forgot_password(request)
        return render(request, template_name='users/forgot_password.html')
    except Exception as ex:
        messages.error(request, ex)
        return HttpResponseRedirect(request.META.get('HTTP_REFERER'))


def reset_link(request, token: str):
    try:
        return UserServices.reset_link(request, token)
    except Exception as ex:
        messages.error(request, ex)
        return HttpResponseRedirect(reverse('login'))


def reset_password(request, user_id: str, token: str):
    try:
        return UserServices.reset_password(request, token, user_id)
    except Exception as ex:
        messages.error(request, ex)
        return HttpResponseRedirect(reverse('login'))


def about(request):
    return render(request, template_name='business/about.html')


def payment_modal(request):
    return render(request, template_name='business/payment_modal.html')


@authentication_required
def profile(request):
    return render(request, template_name='users/profile.html')
