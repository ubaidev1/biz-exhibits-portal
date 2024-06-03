from django.shortcuts import render, get_object_or_404

from businesses.models import Business
from v1.businesses.db_actions.business import BusinessActions
from v1.businesses.pagination import CustomPagination


def business_listing(request):
<<<<<<< HEAD
    businesses = BusinessActions.get_businesses()
    return render(request, 'index.html', {'businesses': businesses})


def business_details(request, pk):
    business = get_object_or_404(Business, pk=pk)
    return render(request, 'business/details.html', {'business': business})
=======
    queryset = BusinessActions.get_businesses()
    paginator = CustomPagination()
    result_page = paginator.paginate_queryset(queryset, request)
    data = paginator.get_paginated_response(result_page)
    return render(request, 'index.html', {'businesses': data})
>>>>>>> origin/main
