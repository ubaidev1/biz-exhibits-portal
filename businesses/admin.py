from django.contrib import admin

from businesses.models.business import Business
from businesses.models.tag import Tag


class TagAdmin(admin.ModelAdmin):
    search_fields = ['name']


admin.site.register(Business)
admin.site.register(Tag, TagAdmin)
