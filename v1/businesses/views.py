from django.shortcuts import render

from v1.businesses.db_actions.business import BusinessActions
from v1.businesses.pagination import CustomPagination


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
