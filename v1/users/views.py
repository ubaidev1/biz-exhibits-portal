from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import HttpResponseRedirect
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse

from businesses.models import Business
from businesses.models import Tag
from decorators import authentication_required
from users.models import UserFavourite
from v1.businesses.db_actions.business import BusinessActions
from v1.users.services.payment import PaymentServices
from v1.users.services.user import UserServices


def index(request):
    queryset = BusinessActions.get_businesses()
    query = request.GET.get('q')
    if query:
        queryset = queryset.filter(Q(company_name__icontains=query) | Q(tag__name__icontains=query))

    selected_tags = request.GET.getlist('tag')
    if selected_tags:
        tag_objects = Tag.objects.filter(name__in=selected_tags)
        queryset = queryset.filter(tag__in=tag_objects).distinct()

    paginator = Paginator(queryset, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    tag_obj = Tag.objects.all()
    if request.user.is_authenticated:
        for business in page_obj:
            business.is_favorite = business.user_favourites.filter(user=request.user).exists()
    else:
        for business in page_obj:
            business.is_favorite = False  # Default to not favorite for unauthenticated users
    context = {
        'page_obj': page_obj,
        'tag_obj': tag_obj,
        'query': query,
        'selected_tags': selected_tags
    }
    return render(request, 'index.html', context)


@login_required
def toggle_favorite(request, business_id):
    business = get_object_or_404(Business, pk=business_id)
    user = request.user

    favorite, created = UserFavourite.objects.get_or_create(user=user, business=business)
    if created:
        messages.success(request, 'Added to favorites.')
    else:
        favorite.delete()
        messages.success(request, 'Removed from favorites.')

    return redirect(request.META.get('HTTP_REFERER'))


@login_required
def user_favorites(request):
    user = request.user
    favorite_businesses = Business.objects.filter(user_favourites__user=user)
    paginator = Paginator(favorite_businesses, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    for business in page_obj:
        business.is_favorite = True
    return render(request, 'business/favourites.html', {'page_obj': page_obj})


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


def payment(request):
    try:
        if request.method == 'POST':
            return PaymentServices.create_payment(request)
        return render(request, template_name='users/payment_modal.html')
    except Exception as ex:
        messages.error(request, ex)
        return HttpResponseRedirect(request.META.get('HTTP_REFERER'))


@authentication_required
def profile(request):
    return render(request, template_name='users/profile.html')
