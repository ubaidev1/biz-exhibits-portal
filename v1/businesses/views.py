from django.shortcuts import render

from v1.businesses.db_actions.business import BusinessActions


def business_listing(request):
    businesses = BusinessActions.get_businesses()
    return render(request, 'index.html', {'businesses': businesses})


def details(request):
    return render(request, template_name='business/details.html')


def about(request):
    return render(request, template_name='business/about.html')


def favourites(request):
    return render(request, template_name='business/favourites.html')


def payment_modal(request):
    return render(request, template_name='business/payment_modal.html')


def profile(request):
    return render(request, template_name='business/profile.html')


def search(request):
    return render(request, template_name='business/search.html')


def tags(request):
    return render(request, template_name='business/tags.html')
