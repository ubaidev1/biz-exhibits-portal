from django.contrib import admin

from businesses.models.business import Business
from businesses.models.tag import Tag

admin.site.register(Business)
admin.site.register(Tag)
