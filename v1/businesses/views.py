from django.shortcuts import render

from v1.businesses.db_actions.business import BusinessActions
from v1.businesses.pagination import CustomPagination


def business_listing(request):
    queryset = BusinessActions.get_businesses()
    paginator = CustomPagination()
    result_page = paginator.paginate_queryset(queryset, request)
    data = paginator.get_paginated_response(result_page)
    return render(request, 'index.html', {'businesses': data})
