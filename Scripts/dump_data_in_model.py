import json

import pandas as pd
from django.db import transaction

from businesses.models import Business, Tag
from property_project.settings import BASE_DIR


def process_row(row, tags):
    def safe_get_value(field, default=None):
        return field if not pd.isna(field) else default

    company_name = safe_get_value(row['Exhibitor name.'])
    owner = safe_get_value(row['principal'])
    cell_phone = safe_get_value(row['cell phone'])
    telephone = safe_get_value(row['Telephone'])
    fax = safe_get_value(row['fax'])
    email = safe_get_value(row['Mail'])
    official_website = safe_get_value(row['Official website'])
    province = safe_get_value(row['province'])
    city = safe_get_value(row['City'])
    address = safe_get_value(row['address'])
    post_code = safe_get_value(row['post code'])
    type_of_enterprise = safe_get_value(row['type of enterprise'])
    enterprise_scale = safe_get_value(row['Enterprise scale'])
    registered_capital = safe_get_value(row['Registered capital'])
    nature_of_enterprise = safe_get_value(row['Nature of Enterprise'])
    established = safe_get_value(row['Established'])
    fair_booth_value = row['Canton Fair Booth']
    fair_booth = []

    if fair_booth_value and not pd.isna(fair_booth_value):
        if isinstance(fair_booth_value, str):
            try:
                fair_booth = json.loads(fair_booth_value)
            except json.JSONDecodeError:
                fair_booth = [fair_booth_value]
        else:
            fair_booth = [fair_booth_value]

    innovation_award = row['Innovation Award'] == 'Y'
    cf_award = row['CF Award'] == 'Y'
    multiple_exhibitions = row['Multiple exhibitions'] == 'Y'
    brand_exhibitors = row['Brand Exhibitors'] == 'Y'
    china_old_name_number = row['China old name Number'] == 'Y'
    rural_revitalization_featured_exhibitors = row['Rural Revitalization Featured Exhibitors'] == 'Y'
    new_exhibitors = row['New Exhibitors'] == 'Y'
    specialized_special_new_enterprise = row['isSpecializedSpecializedSpecialNewEnterprise'] == 'Y'
    green_award_exhibitor = row['Green Award Exhibitor'] == 'Y'
    customs_certified_exhibitors = row['Customs certified exhibitors'] == 'Y'
    high_tech_exhibitors = row['High-tech Exhibitors'] == 'Y'

    main_products = list(
        set([product.strip() for product in str(safe_get_value(row['main products'], "")).split(',')]))
    main_keywords = list(
        set([keyword.strip() for keyword in str(safe_get_value(row['Main keywords'], "")).split(',')]))
    trade_form = list(set([form.strip() for form in str(safe_get_value(row['Trade Form'], "")).split(',')]))
    exhibition_history = list(
        set([history.strip() for history in str(safe_get_value(row['Exhibition History'], "")).split(',')]))

    with transaction.atomic():

        business = Business.objects.create(
            company_name=company_name,
            owner=owner,
            fair_booth=fair_booth,
            cell_phone=cell_phone,
            telephone=telephone,
            fax=fax,
            email=email,
            official_website=official_website,
            province=province,
            city=city,
            address=address,
            post_code=post_code,
            nature_of_enterprise=nature_of_enterprise,
            registered_capital=registered_capital,
            type_of_enterprise=type_of_enterprise,
            main_products=main_products,
            main_keywords=main_keywords,
            established=established,
            innovation_award=innovation_award,
            cf_award=cf_award,
            enterprise_scale=enterprise_scale,
            trade_form=trade_form,
            exhibition_history=exhibition_history,
            multiple_exhibitions=multiple_exhibitions,
            brand_exhibitors=brand_exhibitors,
            china_old_name_number=china_old_name_number,
            rural_revitalization_featured_exhibitors=rural_revitalization_featured_exhibitors,
            new_exhibitors=new_exhibitors,
            specialized_special_new_enterprise=specialized_special_new_enterprise,
            green_award_exhibitor=green_award_exhibitor,
            customs_certified_exhibitors=customs_certified_exhibitors,
            high_tech_exhibitors=high_tech_exhibitors,
        )
        business.tag.set(tags)
        print(f"Business created: {business}")

    print(f"Business fields are created as: {Business.objects.all()}")


def main():
    df = pd.read_excel(f'{BASE_DIR}\\Scripts\\ChinaBizList.xlsx')

    unique_tags = set()
    for tags_str in df['Product ']:
        if tags_str:
            tags_str = str(tags_str)
            for tag in tags_str.split('|'):
                tag = tag.strip().lower()
                if tag not in unique_tags:
                    unique_tags.add(tag)
                    Tag.objects.create(name=tag)
    print("All  tags created ")
    print(Tag.objects.all())
    for index, row in df.iterrows():
        tags = []
        tags_str = row['Product ']
        if tags_str:
            tags_str = str(tags_str)
            for tag_name in tags_str.split('|'):
                tag_name = tag_name.strip().lower()
                if tag_name:
                    tag = Tag.objects.get(name=tag_name)
                    tags.append(tag)
        process_row(row, tags)
