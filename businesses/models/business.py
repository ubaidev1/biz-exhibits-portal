from django.db import models

from businesses.models.tag import Tag
from users.models.base import BaseModel


class Business(BaseModel):
    company_name = models.CharField(max_length=1000)
    tag = models.ManyToManyField(Tag, related_name='businesses')
    fair_booth = models.JSONField(default=list)
    owner = models.CharField(max_length=1000, null=True, blank=True)
    cell_phone = models.CharField(max_length=1000, null=True, blank=True)
    telephone = models.CharField(max_length=1000, null=True, blank=True)
    fax = models.CharField(max_length=1000, null=True, blank=True)
    email = models.EmailField(null=True, blank=True)
    official_website = models.URLField(max_length=1000, null=True, blank=True)
    province = models.CharField(max_length=1000, null=True, blank=True)
    city = models.CharField(max_length=1000, null=True, blank=True)
    address = models.TextField(max_length=1000, null=True, blank=True)
    post_code = models.CharField(max_length=1000, null=True, blank=True)
    main_products = models.JSONField(default=list)
    main_keywords = models.JSONField(default=list)
    established = models.CharField(max_length=1000, null=True, blank=True)
    registered_capital = models.CharField(max_length=1000, null=True, blank=True)
    enterprise_scale = models.CharField(max_length=1000, null=True, blank=True)
    type_of_enterprise = models.CharField(max_length=1000, null=True, blank=True)
    trade_form = models.JSONField(default=list)
    exhibition_history = models.JSONField(default=list)
    nature_of_enterprise = models.CharField(max_length=1000, null=True, blank=True)
    innovation_award = models.BooleanField(default=False)
    cf_award = models.BooleanField(default=False)
    multiple_exhibitions = models.BooleanField(default=False)
    brand_exhibitors = models.BooleanField(default=False)
    china_old_name_number = models.BooleanField(default=False)
    rural_revitalization_featured_exhibitors = models.BooleanField(default=False)
    new_exhibitors = models.BooleanField(default=False)
    specialized_special_new_enterprise = models.BooleanField(default=False)
    green_award_exhibitor = models.BooleanField(default=False)
    customs_certified_exhibitors = models.BooleanField(default=False)
    high_tech_exhibitors = models.BooleanField(default=False)

    def __str__(self):
        return self.company_name
