from django.shortcuts import render, get_object_or_404

from businesses.models import Business
from v1.businesses.db_actions.business import BusinessActions


def business_listing(request):
    businesses = BusinessActions.get_businesses()
    return render(request, 'index.html', {'businesses': businesses})


def business_details(request, pk):
    business = get_object_or_404(Business, pk=pk)
    return render(request, 'business/details.html', {'business': business})
