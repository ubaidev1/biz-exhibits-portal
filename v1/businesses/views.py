from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404
from django.shortcuts import render

from businesses.models import Business, Tag


def details(request):
    return render(request, template_name='business/details.html')


def favourites(request):
    return render(request, template_name='business/favourites.html')


def search(request):
    query = request.GET.get('q')
    queryset = Business.objects.filter(Q(company_name__icontains=query) | Q(tag__name__icontains=query))
    paginator = Paginator(queryset, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    tag_obj = Tag.objects.all()
    return render(request, 'index.html', {'page_obj': page_obj, 'tag_obj': tag_obj})


def tags(request):
    return render(request, template_name='business/tags.html')


def business_details(request, pk):
    business = get_object_or_404(Business, pk=pk)
    return render(request, 'business/details.html', {'business': business})
