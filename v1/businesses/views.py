from django.shortcuts import render

from v1.businesses.db_actions.business import BusinessActions


def business_listing(request):
    businesses = BusinessActions.get_businesses()
    return render(request, 'index.html', {'businesses': businesses})


def details(request):
    return render(request, template_name='business/details.html')


def favourites(request):
    return render(request, template_name='business/favourites.html')


def search(request):
    return render(request, template_name='business/search.html')


def tags(request):
    return render(request, template_name='business/tags.html')
