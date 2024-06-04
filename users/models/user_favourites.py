from django.db import models

from businesses.models import Business
from . import User
from .base import BaseModel


class UserFavourite(BaseModel):
    """
    A model which represents the many-to-many relationship of users and Business which shows user favourite businesses.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="user_favourites")
    business = models.ForeignKey(Business, on_delete=models.CASCADE, related_name="user_favourites")

