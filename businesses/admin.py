from django.contrib import admin

from businesses.models.business import Business
from businesses.models.tag import Tag


class TagAdmin(admin.ModelAdmin):
    search_fields = ['name']


class BusinessAdmin(admin.ModelAdmin):
    search_fields = ['company_name']


admin.site.register(Business, BusinessAdmin)
admin.site.register(Tag, TagAdmin)
