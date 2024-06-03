from django.shortcuts import render

from v1.businesses.db_actions.business import BusinessActions


def business_listing(request):
    businesses = BusinessActions.get_businesses()
    return render(request, 'index.html', {'businesses': businesses})
