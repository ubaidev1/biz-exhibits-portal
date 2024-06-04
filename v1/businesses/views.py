from django.shortcuts import get_object_or_404
from django.shortcuts import render

from businesses.models import Business


def details(request):
    return render(request, template_name='business/details.html')


def favourites(request):
    return render(request, template_name='business/favourites.html')


def search(request):
    return render(request, template_name='business/search.html')


def tags(request):
    return render(request, template_name='business/tags.html')


def business_details(request, pk):
    business = get_object_or_404(Business, pk=pk)
    if request.user.is_authenticated:
        business.is_favorite = business.user_favourites.filter(user=request.user).exists()
    else:
        business.is_favorite = False
    return render(request, 'business/details.html', {'business': business})
