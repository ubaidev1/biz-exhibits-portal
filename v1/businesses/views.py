from django.shortcuts import get_object_or_404
from django.shortcuts import render

from businesses.models import Business


def business_listing(request):
    queryset = BusinessActions.get_businesses()
    paginator = CustomPagination()
    result = paginator.get_paginated_response(int(request.GET.get('page', 1)), queryset)
    return render(request, 'index.html', {'businesses': result})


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
    return render(request, 'business/details.html', {'business': business})
