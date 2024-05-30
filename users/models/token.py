from django.db import models

from users.models.base import BaseModel


class UsedToken(BaseModel):
    """
    Model to store verification tokens and delete them
    """
    email = models.EmailField()
    token = models.CharField(max_length=255)

    def __str__(self):
        return self.token
